# Bitcoin Mining (Crypto Miner): static analysis

Original analysis of a supplied third-party APK. No decompiled code, assets, keys or binaries are included.

## Identity
- Package: `crypto.bitcoin.ethereum.litecoin.cloud.mining.eth.btc.ltc.hash.pool.cloud_mining`
- Version: 1.0.154 (154), target SDK 36
- File size: 42,226,406 bytes
- SHA-256: `18f127413cb8916626ed871b5f7298347d43fcb1db34e3168c523bbdf8f2b619`

## Architecture
- Flutter app. The only app-namespace Java class found is `MainActivity`; the other DEX code sampled is libraries and SDKs.
- Flutter assets include a package named `crypto_stuff` (contract tiers, disclaimers, images).
- This is the base APK only. The manifest requires ABI and density splits, which were not supplied. No native libraries are present, so the compiled Dart business logic cannot be analysed.

## SDKs observed
- Ads and mediation: AppLovin, Pangle (ByteDance), Mintegral, Moloco, Fyber/DT, Unity Ads
- Rewards and offerwalls: adjoe, Fyber offerwall
- Attribution and analytics: AppsFlyer, Singular, Firebase
- Other: Google Play Billing, Huawei HMS

## Monetisation and mining
- `mining-contracts.json` defines tiers with advertised hash rates and Play Billing product IDs (monthly, quarterly, some yearly; subscription and one-off).
- The sampled strings and manifest showed no on-device mining. Whether any remote mining or payout actually happens cannot be verified from this file.

## Privacy-relevant permissions
`PACKAGE_USAGE_STATS`, advertising ID and Ad Services access, boot-completed receiver, notifications, billing.

## To go further
Obtain the matching ABI split (`split_config.arm64_v8a.apk`, containing `libapp.so`). Dart is compiled ahead of time, so even then original source cannot be recovered.
