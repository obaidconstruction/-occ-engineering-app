# O.C.C Engineering App — Authentication Decision

## Version 1.0 decision
Sign-in is intentionally excluded from the first release, following the app owner's decision on 8 December 2026.

- The app opens directly to Home.
- No login or account-creation screen is required.
- Google, Facebook, X/Twitter and Apple sign-in are not included in this version.
- Firebase Authentication is not required or configured for this release.
- No user passwords or account credentials are collected.

## Why Firebase is deferred
The current app focuses on offline engineering calculators, drawing previews and introductory learning content. These features do not require user accounts or a cloud backend.

Firebase may be reconsidered only if a later release needs account-based cloud sync, remote databases, notifications or analytics. Any such change requires a separate product decision and privacy review.

## Future considerations
If account features are introduced later, implement real provider authentication (not decorative buttons), secure session handling, account linking, privacy notice, and account deletion. Do not label a provider as supported until its live configuration and device tests pass.

## Status
No authentication provider or Firebase service is required for v1.0. The app must launch directly into its Home screen.
