# Kalshi Trader Constitution

## Core Principles

### I. Time Is Money
Every millisecond of latency costs edge. Every hour of development delay costs opportunity.
- Prefer tools that optimize for iteration speed: `uv` for package management, `ruff` for linting, `pytest` for testing
- Async-first architecture: all I/O (API calls, WebSocket, DB) must be non-blocking
- Fast feedback loops: tests must run in <10s, lint in <1s, type-check in <5s
- Ship vertical slices daily, not horizontal layers weekly

### II. Correctness Over Cleverness
A trading bot that loses money is worse than no bot at all.
- TDD is non-negotiable: red → green → refactor for every behavioral change
- All order logic must have integration tests against recorded API responses
- Risk checks are mandatory and tested: max position size, max loss per trade, cooldown periods
- Never optimize what you cannot measure: benchmark before and after every perf change

### III. Fail Fast, Fail Safe
Markets are unpredictable. The bot must degrade gracefully, never catastrophically.
- All external calls (Kalshi API, WebSocket) have timeouts, retries, and circuit breakers
- Unhandled exceptions in strategy execution must cancel open orders and halt trading
- Logging is structured (`structlog`) and exhaustive: every order, every fill, every error
- Metrics are exported (`prometheus_client`) for real-time monitoring

### IV. Simplicity Scales
Complex strategies fail in production. Simple strategies with good execution win.
- One strategy per module. No strategy orchestration meta-frameworks.
- Configuration via environment variables (`pydantic-settings`), not code changes
- SQLite for persistence (zero infra), not Postgres or Mongo
- Single-process, single-threaded async event loop. No multiprocessing, no threads.

### V. Traceability
You cannot improve what you cannot trace. Every decision must be reversible and auditable.
- Git commits are atomic: one behavior change per commit, tests pass at every commit
- `autoresearch` runs on every performance-sensitive module after implementation
- `spec-kit` artifacts (`spec.md`, `plan.md`, `tasks.md`) are the source of truth for features
- ADRs record every architectural decision that is hard to reverse

## Technology Stack

| Layer | Tool | Rationale |
|-------|------|-----------|
| Language | Python 3.12+ | Fastest iteration, excellent async support |
| Package Manager | `uv` | 10x faster than pip, written in Rust |
| HTTP/WebSocket | `httpx` / `websockets` | Modern, async-native |
| Validation | `pydantic` v2 | Fast, type-safe, self-documenting |
| Config | `pydantic-settings` | 12-factor app compliant |
| Testing | `pytest` + `pytest-asyncio` | Standard, fast, async-aware |
| Lint/Format | `ruff` | Single tool, replaces black/flake8/isort |
| Types | `mypy` | Catch bugs before runtime |
| Logging | `structlog` | Structured, queryable logs |
| Metrics | `prometheus_client` | Industry standard, zero-config scrape |
| DB | `aiosqlite` | Async SQLite, zero infrastructure |
| CI | GitHub Actions | Native, fast, free for public repos |

## Development Workflow

1. **Trigger**: GitHub Issue labeled `ready-for-agent` kicks off the agentic pipeline
2. **Align**: `/grill-with-docs` or `/speckit.constitution` ensures shared understanding
3. **Specify**: `/speckit.specify` creates `spec.md` with acceptance criteria
4. **Plan**: `/speckit.plan` creates `plan.md` with tech stack and architecture
5. **Taskify**: `/to-issues` breaks plan into vertical-slice issues (AFK vs HITL)
6. **Implement**: `/speckit.implement` + `/tdd` executes each slice with red-green-refactor
7. **Optimize**: `/autoresearch` runs post-implementation on perf-critical paths
8. **Validate**: `/speckit.verify` checks spec compliance + `/speckit.fix-findings` auto-remediates
9. **Merge**: `spec-kit-ci-guard` blocks merge if drift > threshold
10. **Evolve**: `/improve-codebase-architecture` runs weekly to detect entropy

## Governance

- This constitution supersedes all other practices.
- Amendments require an ADR, agent approval, and a migration plan.
- All PRs must pass: `ruff check`, `mypy`, `pytest`, and `spec-kit-ci-guard`.
- Complexity must be justified with a benchmark or a risk assessment.

**Version**: 1.0.0 | **Ratified**: 2026-05-02 | **Last Amended**: 2026-05-02
