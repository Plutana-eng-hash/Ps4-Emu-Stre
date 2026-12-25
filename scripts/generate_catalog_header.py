#!/usr/bin/env python3
"""Generate a C++ catalog header from the canonical JSON catalog."""
import json,pathlib,sys
src=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "catalog/emulators.json")
out=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else "src/catalog_data.hpp")
data=json.loads(src.read_text(encoding="utf-8"))
def q(v): return json.dumps(v or "",ensure_ascii=True)
lines=["#pragma once","#include <cstddef>","struct EmulatorEntry { const char* id; const char* name; const char* systems; const char* status; const char* version; const char* description; const char* source; bool installable; };","static const EmulatorEntry kEmulators[] = {"]
for e in data["emulators"]:
 lines.append(" {%s,%s,%s,%s,%s,%s,%s,%s},"%(q(e["id"]),q(e["name"]),q(",".join(e["systems"])),q(e["status"]),q(e.get("version")),q(e["description"]),q(e["source"]),"true" if e.get("installable") else "false"))
lines += ["};",""]
out.parent.mkdir(parents=True,exist_ok=True);out.write_text("\n".join(lines),encoding="utf-8")
print(f"Generated {out} ({len(data['emulators'])} entries)")
