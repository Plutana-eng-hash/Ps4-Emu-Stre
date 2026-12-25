#!/usr/bin/env bash
# Package a PREBUILT PS4 payload. This script does not compile an application.
set -euo pipefail

: "${OO_PS4_TOOLCHAIN:?Set OO_PS4_TOOLCHAIN to the OpenOrbis toolchain root}"
: "${PS4_PACKAGE_DIR:?Set PS4_PACKAGE_DIR to the prepared app payload directory}"
: "${PS4_CONTENT_ID:?Set PS4_CONTENT_ID to match sce_sys/param.sfo}"
: "${PS4_TITLE_ID:?Set PS4_TITLE_ID to match sce_sys/param.sfo}"

for tool in \
  "$OO_PS4_TOOLCHAIN/bin/linux/create-gp4" \
  "$OO_PS4_TOOLCHAIN/bin/linux/PkgTool.Core"; do
  if [[ ! -x "$tool" ]]; then
    echo "Required executable missing or not executable: $tool" >&2
    exit 1
  fi
done

for file in eboot.bin sce_sys/param.sfo sce_sys/icon0.png; do
  if [[ ! -s "$PS4_PACKAGE_DIR/$file" ]]; then
    echo "Required non-empty payload file missing: $PS4_PACKAGE_DIR/$file" >&2
    exit 1
  fi
done

# The SFO must be prepared by the application build and match the IDs supplied above.
# This script deliberately does not synthesize SFO metadata or a fake eboot.
workdir="$(cd "$PS4_PACKAGE_DIR" && pwd)"
cd "$workdir"

"$OO_PS4_TOOLCHAIN/bin/linux/create-gp4" \
  -out pkg.gp4 \
  --content-id="$PS4_CONTENT_ID" \
  --files "eboot.bin sce_sys/param.sfo sce_sys/icon0.png"

"$OO_PS4_TOOLCHAIN/bin/linux/PkgTool.Core" pkg_build pkg.gp4 .

shopt -s nullglob
packages=( *.pkg )
if (( ${#packages[@]} == 0 )); then
  echo "Packaging command returned but no .pkg file was produced." >&2
  exit 1
fi
printf 'Created package artifact(s):\n'
printf ' - %s\n' "${packages[@]}"
echo "Reminder: packaging success does not prove signing, firmware compatibility, installation, or runtime correctness."
