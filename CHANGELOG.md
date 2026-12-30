# Changelog

## 1.15.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.14.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- `test_async_backend_pins_to_asyncio` test in `backend/tests/test_runner_session.py` verifying the anyio_backend fixture pins pytest-anyio to asyncio, confirming no trio dependency is required for async runner/LLM adapter tests

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- `test_redact_compound_key_with_token_component` test in `backend/tests/test_redaction.py` verifying component-based key matching for compound keys containing "token"


## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Fixed
- Pinned async test backend to asyncio via `anyio_backend` fixture in `backend/tests/conftest.py`; async runner/LLM tests no longer require the undeclared optional `trio` package (previously 10 trio-parametrized failures). Full backend suite: 34 passed.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Fixed
- OIDC bearer token verification now rejects tokens whose `iss` claim does not match the configured OIDC issuer (previously only audience and expiration were checked)
