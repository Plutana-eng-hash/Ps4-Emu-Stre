#!/usr/bin/env python3
"""Validate the emulator metadata without third-party dependencies."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "emulators.json"
SYSTEM_STATUSES = {"candidate", "supported", "unsupported"}
EMULATOR_STATUSES = {
    "historical-ps4-evidence",
    "candidate-unverified",
    "supported",
    "unavailable",
}
REQUIRED_EMULATOR_FIELDS = {
    "id", "name", "systems", "status", "description", "source",
    "download_url", "installable", "evidence",
}


def valid_https_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    systems = data.get("systems")
    emulators = data.get("emulators")
    if not isinstance(systems, list) or not isinstance(emulators, list):
        return ["systems and emulators must be arrays"]

    system_ids: set[str] = set()
    for item in systems:
        if not isinstance(item, dict):
            errors.append("each system must be an object")
            continue
        sid = item.get("id")
        if not isinstance(sid, str) or not sid:
            errors.append("system id must be a non-empty string")
            continue
        if sid in system_ids:
            errors.append(f"duplicate system id: {sid}")
        system_ids.add(sid)
        if item.get("status") not in SYSTEM_STATUSES:
            errors.append(f"{sid}: invalid system status")
        if not item.get("name") or not item.get("summary"):
            errors.append(f"{sid}: name and summary are required")

    if "ps3" not in system_ids:
        errors.append("PS3 must remain explicitly represented")
    elif next(x for x in systems if x.get("id") == "ps3").get("status") != "unsupported":
        errors.append("PS3 must be marked unsupported until verified")

    for required in ("gb", "gbc", "gba"):
        if required not in system_ids:
            errors.append(f"required system missing: {required}")

    emulator_ids: set[str] = set()
    for item in emulators:
        if not isinstance(item, dict):
            errors.append("each emulator must be an object")
            continue
        missing = REQUIRED_EMULATOR_FIELDS - item.keys()
        if missing:
            errors.append(f"emulator missing fields: {sorted(missing)}")
            continue
        eid = item["id"]
        if not isinstance(eid, str) or not eid:
            errors.append("emulator id must be a non-empty string")
            continue
        if eid in emulator_ids:
            errors.append(f"duplicate emulator id: {eid}")
        emulator_ids.add(eid)
        if item["status"] not in EMULATOR_STATUSES:
            errors.append(f"{eid}: invalid emulator status")
        if not valid_https_url(item["source"]):
            errors.append(f"{eid}: source must be HTTPS")
        release = item.get("release_page")
        if release is not None and not valid_https_url(release):
            errors.append(f"{eid}: release_page must be HTTPS or null")
        download = item["download_url"]
        if download is not None and not valid_https_url(download):
            errors.append(f"{eid}: download_url must be HTTPS or null")
        if item["installable"] and (download is None or item["status"] != "supported"):
            errors.append(f"{eid}: installable requires supported status and verified URL")
        if not isinstance(item["systems"], list) or not item["systems"]:
            errors.append(f"{eid}: systems must be a non-empty array")
        elif any(sid not in system_ids for sid in item["systems"]):
            errors.append(f"{eid}: references an unknown system")
        if not item["evidence"]:
            errors.append(f"{eid}: evidence note is required")

    return errors


def main() -> int:
    try:
        data = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Catalog cannot be read: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Catalog valid: {len(data['systems'])} systems, {len(data['emulators'])} emulator entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
