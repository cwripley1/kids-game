#!/usr/bin/env bash
set -euo pipefail

VERSION_CODE="${1:-100}"
VERSION_NAME="${2:-0.1.0}"
APK_OUT="${3:-dino-numbers.apk}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_MAIN="${SCRIPT_DIR}/app/src/main"
BUILD_DIR="${SCRIPT_DIR}/build_cli"

ANDROID_SDK="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-/usr/local/lib/android/sdk}}"
if [[ ! -d "$ANDROID_SDK" ]]; then
  echo "Android SDK not found at $ANDROID_SDK" >&2
  exit 1
fi

BUILD_TOOLS=$(ls -1d "${ANDROID_SDK}"/build-tools/* | sort -V | tail -n 1)
PLATFORM_DIR=$(ls -1d "${ANDROID_SDK}"/platforms/android-* | sort -V | tail -n 1)
ANDROID_JAR="${PLATFORM_DIR}/android.jar"
TARGET_SDK=$(basename "$PLATFORM_DIR" | sed 's/android-//')

echo "Using Android SDK: ${ANDROID_SDK}"
echo "  build-tools: ${BUILD_TOOLS}"
echo "  platform:    ${PLATFORM_DIR} (targetSdk=${TARGET_SDK})"

rm -rf "$BUILD_DIR"
mkdir -p "${BUILD_DIR}/gen" "${BUILD_DIR}/classes" "${BUILD_DIR}/dex"

# 1. Compile Android resources
"${BUILD_TOOLS}/aapt2" compile \
  --dir "${APP_MAIN}/res" \
  -o "${BUILD_DIR}/res.zip"

# 2. Link resources + AndroidManifest + offline HTML assets
"${BUILD_TOOLS}/aapt2" link \
  -I "$ANDROID_JAR" \
  --manifest "${APP_MAIN}/AndroidManifest.xml" \
  --java "${BUILD_DIR}/gen" \
  -A "${APP_MAIN}/assets" \
  --min-sdk-version 24 \
  --target-sdk-version "$TARGET_SDK" \
  --version-code "$VERSION_CODE" \
  --version-name "$VERSION_NAME" \
  --auto-add-overlay \
  -o "${BUILD_DIR}/unsigned.apk" \
  "${BUILD_DIR}/res.zip"

# 3. Compile Java sources
JAVA_FILES=$(find "${BUILD_DIR}/gen" "${APP_MAIN}/java" -name "*.java")
javac \
  -source 11 -target 11 -Xlint:-options \
  -classpath "$ANDROID_JAR" \
  -d "${BUILD_DIR}/classes" \
  $JAVA_FILES

# 4. Convert bytecode to Dalvik DEX
CLASS_FILES=$(find "${BUILD_DIR}/classes" -name "*.class")
"${BUILD_TOOLS}/d8" \
  --release \
  --min-api 24 \
  --lib "$ANDROID_JAR" \
  --output "${BUILD_DIR}/dex" \
  $CLASS_FILES

# 5. Pack classes.dex into APK
(cd "${BUILD_DIR}/dex" && zip -q -u "${BUILD_DIR}/unsigned.apk" classes.dex)

# 6. Align APK
"${BUILD_TOOLS}/zipalign" -p -f 4 "${BUILD_DIR}/unsigned.apk" "${BUILD_DIR}/aligned.apk"

# 7. Sign APK (release keystore if provided, otherwise ephemeral debug keystore)
if [[ -n "${ANDROID_KEYSTORE_PATH:-}" && -f "${ANDROID_KEYSTORE_PATH}" ]]; then
  "${BUILD_TOOLS}/apksigner" sign \
    --ks "${ANDROID_KEYSTORE_PATH}" \
    --ks-key-alias "${ANDROID_KEY_ALIAS}" \
    --ks-pass "env:ANDROID_KEYSTORE_PASSWORD" \
    --key-pass "env:ANDROID_KEY_PASSWORD" \
    --out "$APK_OUT" \
    "${BUILD_DIR}/aligned.apk"
else
  KEYSTORE_TMP="${BUILD_DIR}/debug.keystore"
  keytool -genkeypair -v \
    -keystore "$KEYSTORE_TMP" \
    -storetype PKCS12 \
    -keyalg RSA -keysize 2048 -validity 10000 \
    -alias debug \
    -storepass android -keypass android \
    -dname "CN=Dino Numbers Debug, O=cwripley1, C=US" >/dev/null 2>&1
  "${BUILD_TOOLS}/apksigner" sign \
    --ks "$KEYSTORE_TMP" \
    --ks-key-alias debug \
    --ks-pass pass:android \
    --key-pass pass:android \
    --out "$APK_OUT" \
    "${BUILD_DIR}/aligned.apk"
fi

# 8. Verify APK signature
"${BUILD_TOOLS}/apksigner" verify --verbose "$APK_OUT"
ls -lh "$APK_OUT"
