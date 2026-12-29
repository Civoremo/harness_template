---
name: auth-hardening
description: Harden authentication, sessions, OIDC, and federation using NIST SP 800-63-4 and RFC 9700 from the local auth brief. Use when editing login, session, cookie, token, identity, or authorization code in any stack.
paths:
  - "**/auth/**"
  - "**/*auth*"
  - "**/session*/**"
  - "**/login*/**"
---

# Auth hardening

Read `docs/references/auth-hardening.md` first. Apply it to the project's actual stack.

## Defaults

- Choose AAL/IAL/FAL from impact. Personal-data apps generally need AAL2 or higher.
- Prefer the organization IdP. Use authorization code with PKCE `S256`.
- Validate issuer, audience, signature, expiry, and nonce/state.
- Keep session secrets in `Secure`, `HttpOnly`, `SameSite` cookies for browser apps.
- Document reauthentication timeouts that fit the chosen AAL.
- Enforce authorization on the server.
- Offer phishing-resistant authenticators where the assurance level requires or recommends them, including passkeys or PIV as the IdP supports.

## Do not

- Disable TLS verification
- Skip audience or signature checks
- Store access tokens in `localStorage`
- Hardcode secrets
- Trust identity headers from the browser
- Implement custom cryptography

Load `fed-security` when the federal profile is on and the change affects TLS, dependencies, or headers.
