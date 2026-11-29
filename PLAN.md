# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

async-test-backend-pin

## Roadmap

### open-session-runner-host — Programmatic runner session embedding via openSession API

Status: done

Acceptance:
- External test runners (Pytest, Vitest, Playwright) can embed an e2e session using open_session() with custom target, working directory, and step progress callback
- Session manages complete fixture graph (agent, app, screen, device, network) with idempotent cleanup on exit
- Secret redaction filter scrubs credentials, API keys, and authorization headers from logs and step artifacts
- REST API exposes full session lifecycle: creation, step execution, telemetry collection, and trace export

Implementation: `backend/app/main.py`, `backend/app/core/runner.py`, `backend/app/services/session_service.py`, `backend/app/api/sessions.py`

Tests: `backend/tests/test_runner_session.py`, `backend/tests/test_api_workflows.py`

### agentic-visual-grounding — Agentic multimodal assertion grounding and semantic locator hierarchy

Status: done

Acceptance:
- Accessibility tree parser ranks candidate elements using deterministic role and name heuristics offline
- Opt-in multi-provider LLM adapter supports OpenAI, Anthropic, Gemini, and Ollama with error redaction
- Visual difference scoring detects UI regressions and layout shifts across session checkpoints

Implementation: `backend/app/services/semantic_locator.py`, `backend/app/services/llm_adapters.py`, `backend/app/api/sessions.py`

Tests: `backend/tests/test_semantic_locator.py`, `backend/tests/test_llm_adapters.py`

### replay-evaluation-benchmark — Deterministic replay telemetry and AI/ML locator benchmark suite

Status: done

Acceptance:
- Deterministic test replay reconstructs session step timelines and artifact bundles
- Reproducible benchmark measures semantic locator accuracy vs baseline fuzzy matching across labeled UI workflows

Implementation: `backend/app/services/evaluation_service.py`, `backend/app/evaluation_runner.py`, `backend/app/api/evaluations.py`

Tests: `backend/tests/test_api_workflows.py::test_evaluation_benchmark_workflow`

### enterprise-auth-saml-broker — Keycloak OIDC authentication and upstream SAML IdP broker

Status: done

Acceptance:
- PKCE authorization code flow with state validation and JWKS token verification
- Role-based access control rejecting unauthenticated and unauthorized requests
- Production startup safety refusing local demo mode in production environments

Implementation: `backend/app/core/security.py`, `backend/app/core/config.py`, `backend/app/api/auth.py`, `deploy/keycloak/realm-export.json`

Tests: `backend/tests/test_security_auth.py`

### redaction-pipeline-fixes — Secret redaction pipeline consistency and key matching precision

Status: done

Acceptance:
- Bearer token redaction produces consistent [REDACTED_CREDENTIAL] marker matching test expectations
- Redaction is idempotent: re-redacting already redacted text does not change output
- Generic secret patterns (api_key=value, secret_key: "value", access_token='value') are redacted in raw text
- Sensitive key matching uses exact/prefix/suffix boundaries to avoid false positives on substrings (e.g., 'author_name' not redacted for 'auth')

Implementation: `backend/app/core/redaction.py`

Tests: `backend/tests/test_redaction.py`

### oidc-issuer-validation-fix — OIDC bearer token issuer claim validation

Status: done

Acceptance:
- External OIDC bearer tokens whose issuer claim does not match the configured OIDC issuer are rejected with HTTP 401
- Audience and expiration validation continue to apply unchanged

Implementation: `backend/app/core/security.py`

Tests: `backend/tests/test_security_auth.py::test_token_with_wrong_issuer_rejected`

### async-test-backend-pin — Pin async test backend to asyncio to remove undeclared trio dependency

Status: done

Acceptance:
- Async runner and LLM adapter tests run under asyncio without requiring the optional trio package
- Full backend test suite passes with no ModuleNotFoundError for trio

Implementation: `backend/tests/conftest.py`

Tests: `backend/tests/test_runner_session.py`, `backend/tests/test_llm_adapters.py`

