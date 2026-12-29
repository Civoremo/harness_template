# Auth hardening reference brief

- Reviewed: 2026-12-29
- Digital identity: NIST SP **800-63-4** suite, final July 2025, supersedes 800-63-3
- Implementation resources hub: announced 2026-10-06 at https://pages.nist.gov/800-63-4-Implementation-Resources/
- OAuth security BCP: **RFC 9700** (January 2025)

## NIST 800-63-4 volumes

- SP 800-63-4: Digital Identity Guidelines — https://csrc.nist.gov/pubs/sp/800/63/4/final
- SP 800-63A-4: Identity proofing and enrollment
- SP 800-63B-4: Authentication and authenticator management
- SP 800-63C-4: Federation and assertions
- Online suite: https://pages.nist.gov/800-63-4/

Revision 4 adds or expands risk management, continuous evaluation metrics, identity-proofing fraud controls, injection and forged-media defenses, **syncable authenticators** such as synced passkeys, and subscriber-controlled wallets in federation.

PIV under FIPS 201 still extends these guidelines for federal employees and contractors.

## Assurance levels used in design

Choose IAL / AAL / FAL from impact, not from convenience.

- **AAL2**: multifactor authentication; offer phishing-resistant options. Typical for personal information.
- **AAL3**: phishing-resistant authentication and verifier-compromise protections. Typical for highly sensitive or privileged access.
- **FAL2**: protect against forged assertions and injection attacks in federation.

EO 13681 requires multifactor authentication for applications that make personal data accessible to citizens, which maps to at least AAL2 for those systems.

Phishing resistance means the authenticator cryptographically binds the authentication to the verifier, so a fake site cannot replay the ceremony.

## Session and reauthentication (800-63B-4)

Sessions use a session secret issued at authentication. Do not treat a long-lived "remember me" cookie as a substitute for authentication.

Document risk-based timeouts. Current published bounds:

| Level | Overall timeout | Inactivity timeout |
| --- | --- | --- |
| AAL1 | SHALL establish; SHOULD be ≤ 30 days | optional |
| AAL2 | SHALL establish; SHOULD be ≤ 24 hours | SHOULD be ≤ 1 hour |
| AAL3 | SHALL be ≤ 12 hours | SHOULD be ≤ 15 minutes |

AAL3 reauthentication repeats the full AAL3 ceremony.

Sources: https://pages.nist.gov/800-63-4/sp800-63b/aal/

## OAuth / OIDC rules from RFC 9700

- Use the authorization code flow. Do not use the implicit grant for new work.
- Public clients **MUST** use PKCE.
- Confidential clients **SHOULD** use PKCE.
- Use `S256`. Do not use `plain`.
- Authorization servers must support PKCE and must reject a `code_verifier` if no `code_challenge` was sent.
- Bind `state` / OIDC `nonce` to the user agent transaction.
- Exact redirect URI matching.
- Validate issuer, audience, signature, expiry, and nonce on ID tokens.

RFC 9700: https://www.rfc-editor.org/rfc/rfc9700.html  
PKCE: RFC 7636.

## Application defaults for this template

- Prefer the organization's IdP. For federal workforce login, PIV or derived PIV usually sits in front of that IdP.
- Keep tokens and session secrets out of `localStorage` and client logs.
- Use `Secure`, `HttpOnly`, `SameSite` cookies for browser sessions.
- Enforce authorization on the server for every sensitive route.
- Store client secrets in an approved secret store.
- Disable neither TLS verification nor token audience checks.

## Out of scope for homemade crypto

Do not invent certificate parsers, assertion validators, or password hashes. Use maintained libraries and the agency IdP.
