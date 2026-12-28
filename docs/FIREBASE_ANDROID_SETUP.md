# Firebase Android configuration

This repository now includes the Google Services Gradle plugin and the supplied Firebase Android client configuration.

## Configuration

- Project: `bitcoin-blocks1`
- Android package / application ID: `com.bling.bitcoinblocks`
- Google Services Gradle plugin: `4.6.0`
- Firebase Android BoM: `35.3.0`
- Config file: `app/google-services.json`

The root `build.gradle.kts` declares the Google Services plugin with `apply false`. The app module applies it, which processes `app/google-services.json` and generates Android resources consumed by Firebase SDKs.

## Firebase dependencies

The app module includes Firebase Authentication, Cloud Functions, Remote Config, Cloud Messaging, Analytics, Crashlytics and Play Integrity App Check through the Firebase BoM. Individual Firebase artifacts intentionally do not specify versions.

## Important security notes

The API key in `google-services.json` is an Android client identifier, not a server credential. It is normally distributed with Android apps. Restrict the key in Google Cloud Console to the required APIs and Android application identity (package name and signing certificate SHA-1/SHA-256 as applicable). Apply Firebase Security Rules and server-side authorization; never rely on a client API key to protect data.

Do not commit service-account JSON files, private keys, Admin SDK credentials, signing keys, or other server secrets.

## Build

Use a machine with JDK 17 and Android SDK Platform 36 installed:

```bash
gradle :app:assembleDebug
```

The included minimal activity is only a buildable Android launch target for validating project wiring. It is not the original Unity game or a recreation of its gameplay.
