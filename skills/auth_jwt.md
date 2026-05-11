# Auth JWT Skill

## Purpose
Implement Zero Trust request authentication with signed JWTs and role-aware authorization.

## Hard Rules
- Every protected request must carry a valid JWT.
- Validate signature, expiry, issuer, audience, and subject.
- Deny-by-default for missing/invalid claims.
- Passwords must be hashed; never store raw credentials.
- Security events must be audited.

## Guardrails
- Keep token TTL bounded and explicit.
- Reject tokens with unsupported algorithms.
- Enforce route-level role checks.

## Behavior Pattern (Abstract)
```text
function authorize_request(req, required_roles):
  token = extract_bearer(req)
  claims = verify_jwt(token, keyset, iss, aud)
  if claims.exp < now(): deny("TOKEN_EXPIRED")
  if not role_intersects(claims.roles, required_roles): deny("FORBIDDEN")
  return claims.sub
```
