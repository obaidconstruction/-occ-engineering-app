# O.C.C Engineering App — Authentication

## Required sign-in methods
- Google account (Gmail users sign in with their Google account)
- Facebook
- X (formerly Twitter)
- Sign in with Apple (Apple ID; not a separate iCloud login)

## Recommended implementation
Use Firebase Authentication as the identity provider, with provider-specific OAuth configuration. The app must not treat a decorative sign-in button as working authentication.

## Required behavior
- Require authentication before opening the main app.
- Provide sign-in and account-creation entry points.
- Persist the authenticated session securely and restore it on app launch.
- Provide sign-out.
- Handle cancellation, network errors, disabled providers, and account-linking conflicts clearly.
- Link multiple providers to one Firebase user where possible, so one person does not accidentally create duplicate accounts.
- Store only the minimum profile data needed (provider UID, display name, verified email if available, photo URL if available).
- Never store provider passwords in the app.
- Add privacy notice and account deletion flow before public release.

## External configuration still required
The app owner must configure a Firebase project and enable each provider. Facebook requires a Meta developer app and OAuth redirect configuration. X requires an X developer app and OAuth credentials/redirect configuration. Apple sign-in requires Apple Developer configuration, service identifiers/keys, and the relevant app capability. Secrets must be kept out of source control.

## Acceptance checks
- Each enabled provider completes a real OAuth sign-in and returns a Firebase user.
- A returning user remains signed in after app restart.
- Sign-out returns to the sign-in screen.
- Cancelled/failed sign-ins show a useful message without crashing.
- Account linking is tested to avoid duplicate identities.
- No provider is labelled “working” until its live configuration and device test pass.

## Status
Specification only. Provider buttons, OAuth credentials, Firebase setup, and device testing are not yet confirmed as implemented.
