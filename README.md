# PS4 Emulator Hub — foundation

> **Status: foundation only. This repository did not contain an application when inspected.**
>
> This commit establishes a documented catalog, validation tests, and an opt-in packaging gate. It does **not** contain a PS4 executable, emulator binaries, a native UI, or a verified installable PKG.

## What exists

- `catalog/emulators.json`: data-driven platform and emulator-candidate catalog.
- `scripts/validate_catalog.py`: dependency-free catalog validation.
- `tests/test_catalog.py`: automated catalog checks.
- `.github/workflows/ci.yml`: catalog validation on pushes and pull requests.
- `.github/workflows/ps4-package.yml`: manual, self-hosted packaging gate for a separately built PS4 application.
- `scripts/package_ps4.sh`: packaging wrapper that requires a real app payload and an externally installed OpenOrbis toolchain.

## Current limitations

There is no C/C++/SDL application source, no PS4 rendering or controller code, no network/download implementation, no persistence layer, and no emulator payloads. Consequently, there is no real catalog/store UI, installed-emulator library, download/install/launch flow, or app build target yet. The catalog is descriptive metadata, not an installer.

PS3 is explicitly marked unsupported: no workable PS3-on-PS4 emulator was verified. Game Boy, Game Boy Color, and Game Boy Advance are listed as targets with upstream core options, but their presence here does not prove that a current PS4-compatible core/package is available.

## Development

Requirements: Python 3.10+ (standard library only).

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_catalog.py
```

## Emulator catalog maintenance

Edit `catalog/emulators.json`. Each entry must have a unique ID, system, name, status, source URL, and a short evidence note. Status values are intentionally conservative:

- `historical-ps4-evidence`: a reputable source documents a PS4 port/core historically; this is not a current release guarantee.
- `candidate-unverified`: upstream emulator/core exists, but PS4 compatibility has not been established.
- `unsupported`: no verified viable option; do not offer an install action.

Only add a direct download URL after verifying that it is an authentic project release, appropriate for PS4, and distributable. No ROM or commercial game download links belong in this project.

## Legal-content policy

This repository does not host, index, scrape, or link to commercial ROMs/ISOs. Users must obtain game files through authorized means and comply with applicable law. A future local-file picker must remain user-controlled and must not bypass platform security or content rights.

## PS4 package prerequisites

The package workflow is **not a build-from-source workflow**. It only packages an already-built app payload. It requires:

- A self-hosted GitHub Actions runner with the OpenOrbis toolchain installed.
- `OO_PS4_TOOLCHAIN` set on that runner to the toolchain root.
- `PS4_PACKAGE_DIR` set to a directory containing a built `eboot.bin`, `sce_sys/param.sfo`, and `sce_sys/icon0.png`.
- `PS4_CONTENT_ID` set to a valid project-specific content ID matching the SFO.
- `PS4_TITLE_ID` set to the title ID matching the SFO.

No SDK, signing key, certificate, or proprietary Sony material is committed. Do not put signing material in the repository. The workflow does not claim that a package is retail-signed or installable on an arbitrary PS4. A successful packaging command is not proof of firmware compatibility or runtime correctness.

Run locally after preparing the payload and toolchain:

```sh
export OO_PS4_TOOLCHAIN="/path/to/OpenOrbis-PS4-Toolchain"
export PS4_PACKAGE_DIR="$PWD/build/ps4-package"
export PS4_CONTENT_ID="IV0000-BREWXXXXX_00-APPIDENTIFIER00000"
export PS4_TITLE_ID="BREWXXXXX"
./scripts/package_ps4.sh
```

The example identifiers are placeholders; replace them with valid identifiers and ensure they match the supplied SFO. The package script intentionally refuses to fabricate an executable or SFO.

## GitHub Actions

- **CI** runs catalog validation on pull requests and pushes.
- **PS4 package** is manually dispatched with `build_pkg=true`. It uses a self-hosted runner labelled `ps4-toolchain`; the runner must have the prerequisites above. The resulting PKG is uploaded as a workflow artifact only if packaging succeeds.

## Next engineering milestone

Before a native UI can be implemented, choose and supply/confirm the PS4 application framework and toolchain setup (for example, an OpenOrbis C/C++ application using the SDL2 sample conventions). Then implement the actual app shell, controller focus navigation, safe catalog transport, persistent library, and explicit launch integration. Emulator installation and launching require a defined package format, install permissions, and supported PS4 APIs; none are assumed here.

## Research references

- [OpenOrbis PS4 Toolchain](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain) — open-source homebrew toolchain and tool overview.
- [OpenOrbis: Building Homebrew](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/blob/master/docs/MD/Building%20Homebrew.md) — package structure and required files.
- [OpenOrbis SDL2 sample Makefile](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/blob/master/samples/SDL2/Makefile) — example compiler and packaging conventions.
- [RetroArch platform status](https://www.retroarch.com/platforms.html) — official site currently describes PS4 as coming soon and unofficial versions elsewhere.
- [Libretro: RetroArch 1.7.6 announcement](https://www.libretro.com/index.php/retroarch-1-7-6-released/) — historical PS4 port report and SameBoy core evidence.
- [PSX-Place RetroArch PS4 resource](https://www.psx-place.com/resources/retroarch-ps4.889/) — community-maintained historical port listing; not an official current release channel.
- [SameBoy](https://github.com/LIJI32/SameBoy) and [mGBA](https://github.com/mgba-emu/mgba) — upstream emulator projects; upstream existence is not PS4-port verification.
