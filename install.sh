#!/usr/bin/env sh
set -eu

REPO="MuaraAI/memora"
INSTALL_DIR="${MEMORA_INSTALL_DIR:-$HOME/.local/bin}"
VERSION="${MEMORA_VERSION:-latest}"
ENABLE_SERVICE="${MEMORA_INSTALL_SERVICE:-0}"

for arg in "$@"; do
  case "$arg" in
    --service) ENABLE_SERVICE="1" ;;
  esac
done

OS="$(uname -s)"
ARCH="$(uname -m)"

case "$OS" in
  Linux)
    case "$ARCH" in
      x86_64|amd64) ASSET="memora-linux-x86_64" ;;
      *) echo "Unsupported Linux architecture: $ARCH" >&2; exit 1 ;;
    esac
    ;;
  Darwin)
    case "$ARCH" in
      arm64|aarch64) ASSET="memora-macos-arm64" ;;
      *) echo "Unsupported macOS architecture: $ARCH" >&2; exit 1 ;;
    esac
    ;;
  *)
    echo "Unsupported OS: $OS (use install.ps1 on Windows)" >&2
    exit 1
    ;;
esac

if [ "$VERSION" = "latest" ]; then
  BASE_URL="https://github.com/$REPO/releases/latest/download"
else
  BASE_URL="https://github.com/$REPO/releases/download/$VERSION"
fi

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Downloading $ASSET from $BASE_URL..."
curl -fsSL "$BASE_URL/$ASSET" -o "$TMP_DIR/$ASSET"

if curl -fsSL "$BASE_URL/SHA256SUMS.txt" -o "$TMP_DIR/SHA256SUMS.txt" 2>/dev/null; then
  EXPECTED="$(grep " $ASSET$" "$TMP_DIR/SHA256SUMS.txt" | awk '{print $1}' || true)"
  if [ -n "$EXPECTED" ]; then
    if command -v sha256sum >/dev/null 2>&1; then
      ACTUAL="$(sha256sum "$TMP_DIR/$ASSET" | awk '{print $1}')"
    elif command -v shasum >/dev/null 2>&1; then
      ACTUAL="$(shasum -a 256 "$TMP_DIR/$ASSET" | awk '{print $1}')"
    else
      ACTUAL="$EXPECTED"
    fi
    if [ "$ACTUAL" != "$EXPECTED" ]; then
      echo "SHA-256 verification failed! Expected $EXPECTED, got $ACTUAL" >&2
      exit 1
    fi
    echo "SHA-256 verified."
  fi
fi

mkdir -p "$INSTALL_DIR"
mv "$TMP_DIR/$ASSET" "$INSTALL_DIR/memora"
chmod +x "$INSTALL_DIR/memora"

echo "Installed Memora to $INSTALL_DIR/memora"
"$INSTALL_DIR/memora" version || true
echo "Config & data dir: ${MEMORA_HOME:-$HOME/.memora} (.env, memora.db, logs/)"

if [ "$ENABLE_SERVICE" = "1" ]; then
  echo "Enabling Memora background service..."
  "$INSTALL_DIR/memora" --service
fi

case ":$PATH:" in
  *":$INSTALL_DIR:"*) ;;
  *) echo "Add $INSTALL_DIR to your PATH: export PATH=\"$INSTALL_DIR:\$PATH\"" ;;
esac
