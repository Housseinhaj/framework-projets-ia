#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C

GITLEAKS_VERSION="8.30.1"
case "$(uname -s):$(uname -m)" in
  Darwin:x86_64)
    RELEASE_TARGET="darwin_x64"
    GITLEAKS_SHA256="dfe101a4db2255fc85120ac7f3d25e4342c3c20cf749f2c20a18081af1952709"
    ;;
  Darwin:arm64)
    RELEASE_TARGET="darwin_arm64"
    GITLEAKS_SHA256="b40ab0ae55c505963e365f271a8d3846efbc170aa17f2607f13df610a9aeb6a5"
    ;;
  Linux:x86_64)
    RELEASE_TARGET="linux_x64"
    GITLEAKS_SHA256="551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb"
    ;;
  Linux:aarch64|Linux:arm64)
    RELEASE_TARGET="linux_arm64"
    GITLEAKS_SHA256="e4a487ee7ccd7d3a7f7ec08657610aa3606637dab924210b3aee62570fb4b080"
    ;;
  *)
    printf 'Plateforme non prise en charge : %s %s\n' "$(uname -s)" "$(uname -m)" >&2
    exit 2
    ;;
esac
ARCHIVE="gitleaks_${GITLEAKS_VERSION}_${RELEASE_TARGET}.tar.gz"
BASE_URL="https://github.com/gitleaks/gitleaks/releases/download/v${GITLEAKS_VERSION}"
TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT

curl --fail --silent --show-error --location "${BASE_URL}/${ARCHIVE}" --output "${TEMP_DIR}/${ARCHIVE}"
if command -v sha256sum >/dev/null 2>&1; then
  printf '%s  %s\n' "$GITLEAKS_SHA256" "${TEMP_DIR}/${ARCHIVE}" | sha256sum --check --status
else
  printf '%s  %s\n' "$GITLEAKS_SHA256" "${TEMP_DIR}/${ARCHIVE}" | shasum -a 256 --check --status
fi
tar -xzf "${TEMP_DIR}/${ARCHIVE}" -C "$TEMP_DIR" gitleaks

# Masquer toute valeur détectée dans stdout/stderr. Aucun rapport n'est créé ni téléversé.
"${TEMP_DIR}/gitleaks" git --redact --no-banner --log-level error .
