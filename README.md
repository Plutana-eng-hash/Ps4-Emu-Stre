# PS4 Emulator Hub

A controller-first PS4 homebrew catalog browser built around SDL2 and the OpenOrbis toolchain. Catalog entries are not installable packages unless a verified PS4 build and trusted package URL are supplied.

## Implemented

- Native SDL2 application shell: Home, Catalog, Details and Saved Library screens.
- D-pad/controller A+B navigation, left/right platform filters, SDL text-input search, and keyboard controls for desktop smoke testing.
- JSON-driven catalog generated into a C++ header at build time, with system filters for GB/GBC/GBA/NES/SNES/Genesis/PS3.
- Persistent bookmarks using SDL_GetPrefPath. Bookmarks are not installed applications.
- PS3 explicitly unsupported; GB, GBC, GBA, NES, SNES and Genesis remain upstream candidates without verified PS4 packages.
- Clear disabled install/launch messaging; no ROM hosting, ROM search, copyrighted game downloads, or arbitrary executable downloads.
- OpenOrbis source build, SFO/icon/GP4/PKG packaging and self-hosted GitHub Actions artifact workflow.

## Limitations

Install, update, remove and launch are not implemented: no verified emulator PKG is in the catalog and no supported installed-title manager/launcher integration is established. No emulator binary is bundled. The native SDL2 source has not yet been compiled or tested on a physical PS4. SDL2 and controller support depend on the installed OpenOrbis release and console environment.

A generated PKG does not guarantee retail-firmware installation, signing, firmware compatibility or runtime correctness. Use only a console/environment where you are authorized to run homebrew.

## Local checks

Python 3.10+:
\`\`\`sh
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -v
python3 scripts/generate_catalog_header.py catalog/emulators.json src/catalog_data.hpp
\`\`\`

## PS4 build

Install a complete Linux OpenOrbis PS4 Toolchain release including SDL2 support:
\`\`\`sh
export OO_PS4_TOOLCHAIN=/opt/OpenOrbis-PS4-Toolchain
bash scripts/package_ps4.sh
\`\`\`
The output is \`build/IV0000-BREW00091_00-PS4EMUHUB0000000.pkg\`. Compiler/linker conventions follow the OpenOrbis SDL2 sample; host clang++ and ld.lld must be on PATH.

## GitHub Actions

Catalog CI runs on pull requests and pushes. PS4 packaging runs on manual dispatch or \`v*\` tags and requires a self-hosted Linux runner labelled \`self-hosted\`, \`ps4-toolchain\`, \`linux\`. Install OpenOrbis and SDL2 on that runner and set repository variable \`OO_PS4_TOOLCHAIN\` to the absolute toolchain path. No proprietary Sony SDK or signing secrets are used or committed.

## Catalog maintenance

Edit \`catalog/emulators.json\`; the Makefile regenerates \`src/catalog_data.hpp\`. Keep \`download_url\` null and \`installable\` false until a real PS4-compatible release, trusted host, and distributable terms have been verified. An upstream PC release is not a PS4 package.

## Legal policy

No game files are distributed. Users are responsible for obtaining games through authorized means and complying with applicable law. A future file picker must be local and user-controlled.

## Technical references

- [OpenOrbis PS4 Toolchain](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain)
- [OpenOrbis SDL2 sample Makefile](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/blob/master/samples/SDL2/Makefile)
- [OpenOrbis Building Homebrew](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain/blob/master/docs/MD/Building%20Homebrew.md)
- [RetroArch platform status](https://www.retroarch.com/platforms.html)
- [Libretro historical PS4 port report](https://www.libretro.com/index.php/retroarch-1-7-6-released/)
- [SameBoy](https://github.com/LIJI32/SameBoy) and [mGBA](https://github.com/mgba-emu/mgba) upstream projects; not verified PS4 builds.
