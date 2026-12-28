# Bitcoin Blocks — APK reverse-engineering

This repository contains a static-analysis record and reproducible inspection utilities for the user-supplied `Bitcoin Blocks.apk`.

## Identified application

- Android package: `com.bling.bitcoinblocks`
- App identity: Bitcoin Blocks (Bling)
- Engine: Unity; the package contains Unity runtime data, Addressables configuration, IL2CPP global metadata, and a managed assembly inventory.
- APK SHA-256: `c4741d89f94bd96400c49bfc7cc0ad0a03888df98f08daa40342dd01ae79dc79`

## Included

- `docs/REVERSE_ENGINEERING.md`: evidence-based architecture, feature and SDK inventory, and limitations.
- `tools/inspect_apk.py`: offline ZIP/APK inventory and SHA-256 utility.

## Scope and provenance

An APK is a compiled distribution, not the original Unity project. This repository documents what can be established from the supplied binary. It does not claim to recreate original C# source, Unity scenes, server code, credentials, or production services. Those cannot be reconstructed reliably from package strings and metadata alone. The third-party APK binary and proprietary assets are not redistributed here.

## Run the inspector

```bash
python3 tools/inspect_apk.py "/path/to/Bitcoin Blocks.apk"
```

The tool uses only the Python standard library. It does not execute the APK or contact any remote service.
