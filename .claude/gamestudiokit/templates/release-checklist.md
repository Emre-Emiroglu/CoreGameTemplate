# Release checklist — <version> (<store/track>)

> Owner: release-manager

## Build
- [ ] Version `<x.y.z>`; Android versionCode / iOS build number increased
- [ ] CHANGELOG updated; commit/tag noted: …
- [ ] Release configuration: development build off, logs stripped/limited, IL2CPP, ARM64, AAB (Android)
- [ ] Signing configured (keystore/profiles held by the Head of Studio — not in the repository)
- [ ] Automated tests green (if the testing mode has them); QA sign-off: `Studio/QA/passes/…`

## Compliance (check current store policies)
- [ ] Target API level (Google Play) · minimum OS versions
- [ ] Data safety (Google Play) and App privacy (Apple) match the SDKs shipped
- [ ] ATT prompt before tracking (iOS) · consent management where required (GDPR/UK)
- [ ] Age rating questionnaire · families/children policy if applicable
- [ ] Permissions justified · privacy policy URL live · support contact
- [ ] Third-party licences and generated-asset licences (provenance) OK

## Store
- [ ] Listing per language (`release/store-listing.md`) · screenshots/video per device size
- [ ] IAP products created and priced · ads app IDs set

## Rollout
- [ ] Track: internal → closed/TestFlight → staged % → full
- [ ] Monitoring: crash-free, ANR, KPIs; thresholds to halt
- [ ] Rollback: halt rollout, kill switches (remote config), previous build ready
