#!/usr/bin/env bash
set -euo pipefail
if ! printenv OO_PS4_TOOLCHAIN >/dev/null; then echo "Set OO_PS4_TOOLCHAIN to the OpenOrbis toolchain root" >&2; exit 1; fi
OO_PS4_TOOLCHAIN="$(printenv OO_PS4_TOOLCHAIN)"
command -v clang++ >/dev/null || { echo "clang++ is required on PATH" >&2; exit 1; }
command -v ld.lld >/dev/null || { echo "ld.lld is required on PATH" >&2; exit 1; }
for tool in create-fself create-gp4 PkgTool.Core; do
 test -x "$OO_PS4_TOOLCHAIN/bin/linux/$tool" || { echo "Missing OpenOrbis tool: $OO_PS4_TOOLCHAIN/bin/linux/$tool" >&2; exit 1; }
done
mkdir -p sce_module
for module in libc.prx libSceFios2.prx; do
 if [[ -s "$OO_PS4_TOOLCHAIN/bin/data/modules/$module" ]]; then
  cp "$OO_PS4_TOOLCHAIN/bin/data/modules/$module" "sce_module/$module"
 fi
done
make clean all
echo "PKG generated. This does not certify firmware compatibility, signing, or runtime behavior."
