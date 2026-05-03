# Kalshi Trader — Agent Instructions

<!-- SPECKIT START -->
For additional context about technologies to be used, project structure,
shell commands, and other important information, read the current plan
<!-- SPECKIT END -->

## Project Overview

Agentic Kalshi prediction market trading bot. Built with Spec-Driven Development,
TDD, and continuous autonomous optimization.

**Stack**: Python 3.12, asyncio, httpx, pydantic, structlog, aiosqlite, pytest, ruff
**Runtime**: OpenCode with Spec-Kit + Matt Pocock Skills + Autoresearch
**Principle**: Time is money. Fast iteration, fast feedback, fast execution.

## Agent Skills

### Spec-Kit Commands (OpenCode)
All commands are in `.opencode/command/`:
- `/speckit.constitution` — Create/update project principles
- `/speckit.specify` — Define what to build (requirements)
- `/speckit.plan` — Technical implementation plan
- `/speckit.tasks` — Generate actionable tasks
- `/speckit.taskstoissues` — Convert tasks to GitHub issues
- `/speckit.implement` — Execute implementation
- `/speckit.clarify` — Resolve ambiguities (optional, before plan)
- `/speckit.analyze` — Cross-artifact consistency check (after tasks)
- `/speckit.checklist` — Quality checklist (after plan)

### Matt Pocock Skills (OpenCode Commands)
All commands are in `.opencode/command/`:
- `/tdd` — Red-green-refactor test-driven development
- `/diagnose` — Disciplined debugging loop
- `/to-issues` — Break PRD into vertical-slice issues
- `/to-prd` — Synthesize conversation into PRD
- `/grill-with-docs` — Deep alignment grilling + CONTEXT.md updates
- `/improve-codebase-architecture` — Find deepening opportunities
- `/triage` — Groom issues through state machine

### Autoresearch
- `/autoresearch <goal> <metric>` — Start optimization experiment loop
- `/autoresearch` — Resume from checkpoint
- `/autoresearch off` — Pause experiment

## Domain Knowledge

Before exploring code or implementing:
1. Read `CONTEXT.md` for the shared domain language
2. Read relevant ADRs in `docs/adr/`
3. Use domain vocabulary in all output (issue titles, test names, variable names)

## Issue Tracker

**Backend**: GitHub Issues
**CLI**: `gh`

### Key commands
```bash
# List open issues
gh issue list --state open --json number,title,labels,body

# Create issue
gh issue create --title "..." --body "..." --label "..."

# Update labels
gh issue edit <number> --add-label "..." --remove-label "..."

# Close issue
gh issue close <number> --comment "..."
```

### Triage Labels
| Canonical | GitHub Label | Meaning |
|-----------|-------------|---------|
| needs-triage | `needs-triage` | New issue, not yet evaluated |
| needs-info | `needs-info` | Blocked on missing information |
| ready-for-agent | `ready-for-agent` | Fully specified, safe for autonomous implementation |
| ready-for-human | `ready-for-human` | Requires human judgment (design, architecture, business) |
| wontfix | `wontfix` | Out of scope or rejected |

## Development Workflow

### Phase 1: Align
Run `/grill-with-docs` or `/speckit.constitution` to establish shared understanding.
Output: Updated `CONTEXT.md`, ADRs, constitution.

### Phase 2: Specify
Run `/speckit.specify` to create `spec.md`.
Input: Feature request or PRD.
Output: `.specify/specs/<branch>/spec.md`

### Phase 3: Plan
Run `/speckit.plan` to create `plan.md`.
Output: `.specify/specs/<branch>/plan.md`, `data-model.md`, `contracts/`

### Phase 4: Taskify
Run `/to-issues` or `/speckit.taskstoissues` to break plan into issues.
Output: GitHub issues labeled `needs-triage`, then groomed to `ready-for-agent`.

### Phase 5: Implement
Run `/speckit.implement` or `/tdd` per issue.
Rules:
- One vertical slice per commit
- Tests pass at every commit
- Use `CONTEXT.md` vocabulary
- Respect ADRs

### Phase 6: Optimize
Run `/autoresearch` on performance-critical modules.
Output: `autoresearch.jsonl`, `autoresearch-dashboard.md`

### Phase 7: Validate
Run `/speckit.verify` and `/speckit.fix-findings`.
Output: Compliance report, auto-fixed code.

### Phase 8: Merge
CI runs `ruff check`, `mypy`, `pytest`, `spec-kit-ci-guard`.
Human approval required only for HITL-labeled issues.

## Shell Commands

### Install dependencies
```bash
uv sync --extra dev
```

### Run tests
```bash
uv run pytest -xvs
# Parallel:
uv run pytest -xvs -n auto
```

### Lint and format
```bash
uv run ruff check src/ tests/
uv run ruff format src/ tests/
```

### Type check
```bash
uv run mypy src/
```

### Run bot
```bash
uv run python -m kalshi_trader
```

## Architecture

```
src/kalshi_trader/
├── api/          # Kalshi REST API + WebSocket client
├── models/       # pydantic models (Order, Position, Market, etc.)
├── strategies/   # Trading strategies (one per module)
├── risk/         # Risk management (position limits, circuit breakers)
├── execution/    # Order placement, fill tracking, position updates
└── config/       # Settings, env var parsing
```

## Governance

- Constitution is in `.specify/memory/constitution.md`
- ADRs are in `docs/adr/`
- Specs are in `.specify/specs/<branch>/`
- This file (`AGENTS.md`) is the single source of truth for agent behavior

**Version**: 1.0.0 | **Updated**: 2026-05-02
