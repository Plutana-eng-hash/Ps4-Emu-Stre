#!/usr/bin/env bash
set -euo pipefail
: "\${OO_PS4_TOOLCHAIN:?Set OO_PS4_TOOLCHAIN to the OpenOrbis toolchain root}"
command -v clang++ >/dev/null || { echo "clang++ is required on PATH" >&2; exit 1; }
command -v ld.lld >/dev/null || { echo "ld.lld is required on PATH" >&2; exit 1; }
for tool in create-fself create-gp4 PkgTool.Core; do
 test -x "$OO_PS4_TOOLCHAIN/bin/linux/$tool" || { echo "Missing OpenOrbis tool: $OO_PS4_TOOLCHAIN/bin/linux/$tool" >&2; exit 1; }
done
make clean all
echo "PKG generated. This does not certify firmware compatibility, signing, or runtime behavior."
