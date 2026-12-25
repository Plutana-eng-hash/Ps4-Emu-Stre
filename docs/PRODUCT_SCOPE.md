# Product scope and implementation status

## Implemented native interface

The SDL2 application provides Home, Catalog, Details, and Saved Library screens. Navigation uses D-pad/controller A and B, shoulder buttons for section shortcuts, and keyboard equivalents for desktop smoke testing. The catalog header is generated from JSON so catalog maintenance does not duplicate UI code. Bookmarks persist using SDL_GetPrefPath.

## Deliberately unavailable

Install, update, remove, and launch are disabled because the catalog contains no verified PS4-compatible downloadable emulator package and the repository has no established package-manager / installed-title launch integration. A bookmark is not an installed app. Do not label bookmarks as installed.

## Security and legal constraints

No ROM links or game downloads. No arbitrary downloaded executables. Any future package integration must use a trusted allowlist, publisher hashes/signatures where available, bounded staged downloads, package metadata validation, explicit confirmation, and platform-reported success. Local game file selection must be user-controlled and respect applicable law.

## Platform build boundary

The native shell is an SDL2/OpenOrbis application source target. It must be compiled with a locally installed toolchain; proprietary Sony SDK files and signing keys are not committed. A successfully generated PKG does not prove installability, firmware compatibility, signing status, or runtime correctness.
