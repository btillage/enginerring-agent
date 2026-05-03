"""Project scaffolding templates."""

from pathlib import Path

CONSTITUTION_TEMPLATE = """# {name} Constitution

## Core Principles

### I. Time Is Money
Every millisecond of latency costs edge. Every hour of development delay costs opportunity.
- Prefer tools that optimize for iteration speed
- Async-first architecture: all I/O must be non-blocking
- Fast feedback loops: tests <10s, lint <1s, type-check <5s
- Ship vertical slices daily

### II. Correctness Over Cleverness
A system that loses money is worse than no system at all.
- TDD is non-negotiable: red → green → refactor for every behavioral change
- All logic must have integration tests
- Never optimize what you cannot measure

### III. Fail Fast, Fail Safe
Systems must degrade gracefully, never catastrophically.
- All external calls have timeouts, retries, and circuit breakers
- Unhandled exceptions must cancel operations and halt execution
- Logging is structured and exhaustive
- Metrics are exported for real-time monitoring

### IV. Simplicity Scales
Complex systems fail in production. Simple systems with good execution win.
- One concern per module
- Configuration via environment variables, not code changes
- Single-process, single-threaded async event loop

### V. Traceability
Every decision must be reversible and auditable.
- Git commits are atomic: one behavior change per commit
- Spec-kit artifacts are the source of truth for features
- ADRs record every architectural decision

## Technology Stack

| Layer | Tool | Rationale |
|-------|------|-----------|
| Language | Python 3.12+ | Fastest iteration, excellent async support |
| Package Manager | uv | 10x faster than pip |
| Validation | pydantic v2 | Fast, type-safe, self-documenting |
| Config | pydantic-settings | 12-factor app compliant |
| Testing | pytest + pytest-asyncio | Standard, fast, async-aware |
| Lint/Format | ruff | Single tool, replaces black/flake8/isort |
| Types | mypy | Catch bugs before runtime |
| Logging | structlog | Structured, queryable logs |
| Metrics | prometheus_client | Industry standard |
| DB | aiosqlite | Async SQLite, zero infrastructure |

## Development Workflow

1. Create issue → 2. Triage to `ready-for-agent` → 3. Run pipeline → 4. Validate → 5. Merge

## Governance

- This constitution supersedes all other practices.
- Amendments require an ADR, agent approval, and a migration plan.
- All PRs must pass: ruff check, mypy, pytest, spec-kit-ci-guard.

**Version**: 1.0.0 | **Ratified**: {date} | **Last Amended**: {date}
"""

AGENTS_TEMPLATE = """# {name} — Agent Instructions

## Project Overview

{name} — Built with Agentic SDLC, TDD, and continuous autonomous optimization.

**Stack**: Python 3.12, asyncio, pydantic, structlog, pytest, ruff
**Runtime**: OpenCode with Spec-Kit + Autoresearch
**Principle**: Time is money. Fast iteration, fast feedback, fast execution.

## Agent Skills

### Spec-Kit Commands
- `/speckit.constitution` — Create/update project principles
- `/speckit.specify` — Define what to build
- `/speckit.plan` — Technical implementation plan
- `/speckit.tasks` — Generate actionable tasks
- `/speckit.implement` — Execute implementation

### Autoresearch
- `/autoresearch <goal> <metric>` — Start optimization experiment
- `/autoresearch` — Resume from checkpoint
- `/autoresearch off` — Pause experiment

## Domain Knowledge

Before exploring code or implementing:
1. Read `CONTEXT.md` for shared domain language
2. Read relevant ADRs in `docs/adr/`
3. Use domain vocabulary in all output

## Development Workflow

### Phase 1: Align
Run `/grill-with-docs` or `/speckit.constitution`.

### Phase 2: Specify
Run `/speckit.specify` → `/speckit.plan` → `/speckit.tasks`.

### Phase 3: Implement
Run `/speckit.implement` or `/tdd`.

### Phase 4: Optimize
Run `/autoresearch` on performance-critical modules.

### Phase 5: Validate
Run `ruff check`, `mypy`, `pytest`.

### Phase 6: Merge
CI gates, human approval for HITL issues.

## Shell Commands

```bash
# Install dependencies
uv sync --extra dev

# Run tests
uv run pytest -xvs

# Lint and format
uv run ruff check src/ tests/
uv run ruff format src/ tests/

# Type check
uv run mypy src/
```

## Governance

- Constitution: `.specify/memory/constitution.md`
- ADRs: `docs/adr/`
- Specs: `.specify/specs/<branch>/`
- This file is the single source of truth for agent behavior
"""

CONTEXT_TEMPLATE = """# {name} Domain Language

## Core Concepts

<!-- Define your domain terms here -->

### ExampleEntity
Description of this entity and its role in the system.

## Synonyms to Avoid

| Preferred | Avoid |
|-----------|-------|
| example | bad_name, old_name |

## Example Dialogue

> "An ExampleEntity processes a Request and produces a Result."
"""


def write_all(target: Path, name: str) -> None:
    """Write all template files to a new project."""
    from datetime import datetime

    date = datetime.now().strftime("%Y-%m-%d")

    (target / ".specify" / "memory" / "constitution.md").write_text(
        CONSTITUTION_TEMPLATE.format(name=name, date=date)
    )
    (target / "AGENTS.md").write_text(AGENTS_TEMPLATE.format(name=name))
    (target / "CONTEXT.md").write_text(CONTEXT_TEMPLATE.format(name=name))

    # Create __init__.py
    pkg_name = name.replace("-", "_")
    init_content = f'"""{name}"""\n\n__version__ = "0.1.0"\n'
    (target / "src" / pkg_name / "__init__.py").write_text(init_content)

    # Create basic pyproject.toml
    pyproject = f'''[project]
name = "{name}"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.12"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-asyncio>=0.23",
    "ruff>=0.4",
    "mypy>=1.10",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/{pkg_name}"]

[tool.ruff]
target-version = "py312"
line-length = 100

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
'''
    (target / "pyproject.toml").write_text(pyproject)

    # Create README
    (target / "README.md").write_text(f"# {name}\n\nBuilt with Agentic SDLC.\n")
