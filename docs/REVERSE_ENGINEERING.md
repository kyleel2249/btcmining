# Reverse-engineering notes: Bitcoin Blocks

## 1. Evidence and identification

Analysis target: user-supplied `Bitcoin Blocks.apk`.

| Property | Finding |
|---|---|
| Android package | `com.bling.bitcoinblocks` |
| Unity application identifier found in metadata | `BITCOIN_BLOCKS_ANDROID` |
| APK size | 160,775,105 bytes |
| SHA-256 | `c4741d89f94bd96400c49bfc7cc0ad0a03888df98f08daa40342dd01ae79dc79` |
| Unity Addressables version | 2.8.1 |
| Android Gradle Plugin metadata | 8.10.0 |
| Main Unity data file | `assets/bin/Data/data.unity3d` (42,146,162 bytes) |
| IL2CPP metadata | `assets/bin/Data/Managed/Metadata/global-metadata.dat` (7,333,936 bytes) |

The APK has 2,873 ZIP entries, including 13 DEX files (12 root DEX files plus the Audience Network DEX files), Unity data and Addressables bundles. The presence of Unity runtime data and a global IL2CPP metadata file is strong evidence of a Unity IL2CPP application. DEX files also contain Android integration and third-party SDK code.

## 2. High-level application architecture

The available artifacts indicate these layers:

1. **Unity client** — Unity player, scene/data bundles, Addressables, UI and game runtime.
2. **Bling shared application SDK** — account/session, dashboard, profile, rewards, streaks, quests, referrals, cash-out and wallet integration.
3. **Game-specific assemblies** — `Assembly-CSharp.dll`, `Game.Scripts.dll`, and related game assemblies are listed in `ScriptingAssemblies.json`; native IL2CPP metadata is present. Managed assembly names are inventory evidence, not recovered source code.
4. **Remote services** — Firebase Authentication, Functions, Remote Config, Messaging, Analytics, Crashlytics and App Check components are present in the package.
5. **Monetization/attribution** — multiple ad mediation and attribution SDKs are bundled (see section 5).
6. **External wallet handoff** — metadata contains Lightning-wallet selection and cash-out integration concepts.

## 3. Feature inventory supported by metadata and strings

The following features are evidenced by symbols, UI strings, component names or runtime registrations in the APK. This is not a claim that every feature is enabled for every account or region.

### Account and dashboard
- Sign-in, email verification, account identity/profile and account state handling.
- Dashboard navigation and return-to-dashboard transitions.
- Referral token creation, referral links, referral ledger and referral information.
- User configuration refresh and upgrade/version checks.

### Rewards and engagement
- Bling Points, reward configuration, reward claiming and reward progress.
- Daily streak windows, streak tiers, streak points and streak reward handling.
- Quest categories, quest lists, quest completion and quest reward displays.
- Reward types include Bling Points, streak points/tokens, multipliers and image rewards.
- Multiplier activation and stacking-multiplier UI.
- Fishing minigame integration, collection, leaderboard and streak configuration flags.

### Wallet and cash-out
- Cash-out configuration and availability checks.
- Cash-out verification and completion/error/pending states.
- Lightning wallet recommendations, supported-wallet lists and wallet selection.
- Web and manual-invoice Lightning cash-out paths are named in the metadata.
- Bitcoin exchange-rate and Bitcoin amount concepts appear in metadata.

**Important:** these strings establish client-side integration points only. They do not prove that a real payment was processed, identify current payout rules, or disclose server-side eligibility and exchange-rate calculations.

### Game identity
- The application package and internal app identifier identify the Bitcoin Blocks game within the Bling app family.
- The binary contains Unity game data and a large Addressables bundle for Android content.
- The exact gameplay rules, level map, collision/physics rules, reward calculation and server validation cannot be established from the high-level inventory alone.

## 4. Unity/IL2CPP evidence

Files and metadata inspected:
- `assets/bin/Data/data.unity3d`
- `assets/bin/Data/Managed/Metadata/global-metadata.dat`
- `assets/bin/Data/ScriptingAssemblies.json`
- `assets/bin/Data/RuntimeInitializeOnLoads.json`
- `assets/aa/settings.json`
- `assets/aa/AddressablesLink/link.xml`
- `assets/aa/Android/*.bundle`

The managed assembly inventory includes `Assembly-CSharp.dll`, `Game.Scripts.dll`, `BlingSDK.dll`, `FishingMinigame.dll`, `SharedSDK.dll`, `AdjustSdk.Scripts.dll`, `MaxSdk.Scripts.dll`, `Firebase.*` and Unity modules.

The Addressables settings identify Android as the build target, Addressables 2.8.1, a local runtime catalog path and a maximum of three concurrent web requests.

### What can be recovered next with dedicated tooling
- Decode the binary Android manifest and enumerate component declarations/permissions.
- Parse IL2CPP metadata with a compatible version of Il2CppDumper or Cpp2IL and matching native libraries, if available.
- Parse Unity serialized files and Addressables bundles with a compatible Unity asset parser.
- Reconstruct scene/object relationships and extract UI assets for documentation.
- Trace networking endpoints and request/response models from code and runtime captures where lawfully available.

## 5. Third-party SDK inventory

Evidence in the manifest, DEX files, metadata and Unity assembly list includes:
- Firebase Auth, Functions, Remote Config, Messaging, Analytics, Crashlytics, Installations and App Check.
- Google Play services and Play Core.
- Facebook Unity SDK / Audience Network.
- AppLovin MAX and mediation adapters.
- Unity Ads / LevelPlay / IronSource.
- Chartboost, Bigo Ads, BidMachine, InMobi, Vungle, Mintegral and other mediation components.
- Adjust attribution.
- Adjoe rewards integration.
- WebView and browser/custom-tabs integrations.

Bundled SDK presence is not proof that each SDK is initialized or actively serving in a particular runtime session. No API keys, tokens or private service credentials are reproduced in this report.

## 6. Security and privacy review points

The APK includes account, wallet and cash-out related functionality. A production reimplementation should:
- Treat the backend as authoritative for balances, reward grants, quest completion, streak state, eligibility and cash-out.
- Never trust client-side balance or reward values.
- Use authenticated, short-lived sessions and server-side authorization.
- Protect wallet handoff and payout confirmation against replay and tampering.
- Keep secrets out of the APK and source repository.
- Apply rate limits, idempotency keys and auditable transaction states.
- Avoid logging email addresses, access tokens, wallet identifiers or other personal data.
- Review ad SDK permissions, tracking consent and data disclosures before release.

## 7. Reverse-engineering boundary

This is a static, evidence-based inventory, not a full source decompilation. The APK does not contain the original Unity project in editable form. IL2CPP converts managed code into native code and the metadata does not by itself provide original C# method bodies. Unity scene and asset data also require format-aware parsing.

Consequently, the following are **not claimed as reconstructed**:
- Original C# source and complete class/method implementations.
- Original Unity editor project, scenes, prefabs and build pipeline.
- Backend source, database schema, API secrets or operational configuration.
- Exact mining/earning economics, payout rates, server-side fraud rules or reward algorithms.
- Fully working cash-out, wallet or reward services.

A faithful functional clone would require additional lawful evidence: compatible native libraries, parsed Unity assets, observed UI flows, documented backend APIs or an independently implemented backend. Do not use the original app's credentials or impersonate its services.

## 8. Reproducibility

Run:

```bash
python3 tools/inspect_apk.py "/path/to/Bitcoin Blocks.apk"
```

The inspector reports the archive inventory, selected Unity artifacts and a SHA-256 fingerprint. It does not install, execute, patch or communicate with the APK.
