#!/usr/bin/env python3
"""Offline structural inventory for an Android APK (standard library only)."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import zipfile
from collections import Counter

SELECTED = (
    "AndroidManifest.xml",
    "assets/aa/settings.json",
    "assets/bin/Data/ScriptingAssemblies.json",
    "assets/bin/Data/RuntimeInitializeOnLoads.json",
    "assets/bin/Data/Managed/Metadata/global-metadata.dat",
    "assets/bin/Data/data.unity3d",
    "assets/aa/AddressablesLink/link.xml",
)

def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("apk", help="path to the APK file")
    args = p.parse_args()
    path = os.path.abspath(args.apk)
    if not os.path.isfile(path):
        p.error(f"file does not exist: {path}")
    print(f"File: {path}")
    print(f"Size: {os.path.getsize(path):,} bytes")
    print(f"SHA-256: {sha256(path)}")
    try:
        with zipfile.ZipFile(path) as z:
            infos = z.infolist()
            print(f"ZIP entries: {len(infos):,}")
            print("Top-level file classes:")
            ext = Counter(os.path.splitext(i.filename)[1].lower() or "[no extension]" for i in infos)
            for suffix, count in ext.most_common(20):
                print(f"  {suffix}: {count}")
            print("Selected artifacts:")
            by_name = {i.filename: i for i in infos}
            for name in SELECTED:
                item = by_name.get(name)
                if item:
                    print(f"  {name}: {item.file_size:,} bytes")
                else:
                    print(f"  {name}: absent")
            dex = [i for i in infos if i.filename.endswith(".dex")]
            print(f"DEX files: {len(dex)}")
            for item in dex:
                print(f"  {item.filename}: {item.file_size:,} bytes")
            for name in ("assets/aa/settings.json", "assets/bin/Data/ScriptingAssemblies.json"):
                if name in by_name:
                    try:
                        data = json.loads(z.read(name).decode("utf-8"))
                        print(f"JSON summary ({name}):")
                        if name.endswith("settings.json"):
                            for key in ("m_buildTarget", "m_AddressablesVersion", "m_maxConcurrentWebRequests"):
                                if key in data:
                                    print(f"  {key}: {data[key]}")
                        else:
                            print(f"  assembly names: {len(data.get('names', []))}")
                            for assembly in data.get("names", []):
                                if assembly in ("Assembly-CSharp.dll", "Game.Scripts.dll", "BlingSDK.dll", "FishingMinigame.dll"):
                                    print(f"    {assembly}")
                    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                        print(f"  Could not parse JSON: {exc}")
    except zipfile.BadZipFile:
        p.error("input is not a readable ZIP/APK archive")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
