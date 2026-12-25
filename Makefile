TITLE := PS4 Emulator Hub
VERSION := 0.1
TITLE_ID ?= BREW00091
CONTENT_ID ?= IV0000-BREW00091_00-PS4EMUHUB0000000
OO_PS4_TOOLCHAIN ?=
BUILD := build
MODULE_FILES := $(wildcard sce_module/*.prx)
OBJ := $(BUILD)/main.o
ELF := $(BUILD)/Ps4EmuHub.elf
OELF := $(BUILD)/Ps4EmuHub.oelf
LIBS := -lc -lkernel -lc++ -lSceUserService -lSceVideoOut -lSceAudioOut -lScePad -lSceSysmodule -lSceFreeType -lSDL2
CFLAGS := --target=x86_64-pc-freebsd12-elf -fPIC -funwind-tables -c -isysroot $(OO_PS4_TOOLCHAIN) -isystem $(OO_PS4_TOOLCHAIN)/include -isystem $(OO_PS4_TOOLCHAIN)/include/c++/v1
LDFLAGS := -m elf_x86_64 -pie --script $(OO_PS4_TOOLCHAIN)/link.x --eh-frame-hdr -L$(OO_PS4_TOOLCHAIN)/lib $(LIBS) $(OO_PS4_TOOLCHAIN)/lib/crt1.o
ifeq ($(shell uname -s),Darwin)
BIN := macos
else
BIN := linux
endif
.PHONY: all clean
all: $(BUILD)/$(CONTENT_ID).pkg
src/catalog_data.hpp: catalog/emulators.json scripts/generate_catalog_header.py
	python3 scripts/generate_catalog_header.py $< $@
sce_sys/icon0.png: scripts/create_icon.py
	python3 scripts/create_icon.py
$(BUILD):
	mkdir -p $(BUILD)
$(OBJ): src/main.cpp src/catalog_data.hpp | $(BUILD)
	clang++ $(CFLAGS) -o $@ src/main.cpp
$(ELF): $(OBJ)
	ld.lld $(LDFLAGS) -o $@ $<
$(OELF): $(ELF)
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/create-fself -in=$< -out=$@ --eboot "eboot.bin" --paid 0x3800000000000011
sce_sys/param.sfo:
	mkdir -p sce_sys
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_new $@
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ APP_TYPE --type Integer --maxsize 4 --value 1
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ APP_VER --type Utf8 --maxsize 8 --value '$(VERSION)'
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ ATTRIBUTE --type Integer --maxsize 4 --value 0
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ CATEGORY --type Utf8 --maxsize 4 --value gd
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ CONTENT_ID --type Utf8 --maxsize 48 --value '$(CONTENT_ID)'
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ DOWNLOAD_DATA_SIZE --type Integer --maxsize 4 --value 0
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ SYSTEM_VER --type Integer --maxsize 4 --value 0
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ TITLE --type Utf8 --maxsize 128 --value '$(TITLE)'
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ TITLE_ID --type Utf8 --maxsize 12 --value '$(TITLE_ID)'
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core sfo_setentry $@ VERSION --type Utf8 --maxsize 8 --value '$(VERSION)'
$(BUILD)/$(CONTENT_ID).pkg: $(OELF) sce_sys/param.sfo sce_sys/icon0.png
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/create-gp4 -out pkg.gp4 --content-id=$(CONTENT_ID) --files "eboot.bin sce_sys/param.sfo sce_sys/icon0.png $(MODULE_FILES)"
	$(OO_PS4_TOOLCHAIN)/bin/$(BIN)/PkgTool.Core pkg_build pkg.gp4 .
	mv "$(CONTENT_ID).pkg" "$@"
	@test -s "$@" || { echo "PKG was not produced at $@"; exit 1; }
clean:
	rm -rf $(BUILD) pkg.gp4 "$(CONTENT_ID).pkg" eboot.bin sce_sys/param.sfo sce_sys/icon0.png src/catalog_data.hpp
