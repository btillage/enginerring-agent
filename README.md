# Agentic SDLC

> A reusable Python framework for autonomous software development. Ships with an 8-phase pipeline, OpenCode integration, and built-in dogfooding via a Kalshi trading bot example.

## Install

```bash
# Via uv (recommended)
uv tool install agentic-sdlc

# Via pip
pip install agentic-sdlc

# From source
git clone https://github.com/yourname/agentic-sdlc.git
cd agentic-sdlc
uv sync --extra dev
```

## Quick Start

### 1. Scaffold a new project

```bash
agentic-sdlc init my-project
cd my-project
```

This creates:
```
my-project/
├── src/my_project/
├── tests/
├── docs/adr/
├── .opencode/command/
├── .specify/memory/constitution.md
├── AGENTS.md
├── CONTEXT.md
└── pyproject.toml
```

### 2. Create a GitHub issue

Label it `ready-for-agent` when it's fully specified.

### 3. Run the pipeline

```bash
# Process specific issue
agentic-sdlc run --issue 42

# Process all ready-for-agent issues
agentic-sdlc run --all

# With human-in-the-loop gates
agentic-sdlc run --issue 42 --hitl
```

### 4. Check status

```bash
agentic-sdlc status
```

## Python API

```python
from agentic_sdlc import Orchestrator, OrchestratorConfig

config = OrchestratorConfig(
    hitl_mode=False,
    skip_optimize=True,
    max_retries=3,
)

orch = Orchestrator(config)
orch.process_issue(42)
```

## OpenCode Commands

When using OpenCode as your agent runtime, these slash commands are available:

```
/init my-project              # Scaffold new project
/sdlc-pipeline --issue 42     # Run full pipeline
/speckit.constitution         # Update project principles
/speckit.specify              # Create specification
/speckit.plan                 # Create implementation plan
/speckit.implement            # Execute implementation
/tdd                          # Test-driven development
/diagnose                     # Debug failures
/autoresearch                 # Optimize performance
/triage                       # Groom issues
```

## The 8-Phase Pipeline

| Phase | What It Does | Agent Command |
|-------|-------------|---------------|
| `01-align` | Validates constitution + CONTEXT.md, creates branch | `/grill-with-docs` |
| `02-specify` | Generates `spec.md` from issue body | `/speckit.specify` |
| `03-plan` | Generates `plan.md` with architecture | `/speckit.plan` |
| `04-task` | Breaks plan into `tasks.md` | `/to-issues` |
| `05-implement` | TDD execution (red-green-refactor) | `/tdd` |
| `06-optimize` | Autoresearch loop (performance) | `/autoresearch` |
| `07-validate` | ruff + mypy + pytest + auto-fix | `/speckit.verify` |
| `08-merge` | Push branch, create PR, link issue | `/speckit.taskstoissues` |

## Architecture

```
src/agentic_sdlc/
├── cli.py              # typer CLI entry point
├── orchestrator.py     # Core pipeline engine
├── lib/
│   ├── state.py        # JSON state persistence
│   ├── tracker.py      # GitHub CLI wrapper
│   └── failover.py     # Recovery strategies
├── phases/
│   ├── align.py
│   ├── specify.py
│   ├── plan.py
│   ├── task.py
│   ├── implement.py
│   ├── optimize.py
│   ├── validate.py
│   └── merge.py
└── templates.py        # Project scaffolding
```

## Configuration

Set via environment variables or CLI flags:

```bash
export HITL_MODE=1        # Pause for approval at gates
export SKIP_OPTIMIZE=1    # Skip autoresearch phase
export SKIP_VALIDATE=1    # Skip verify/fix-findings phase
export MAX_RETRIES=3      # Max retries per phase
```

## Example: Kalshi Trading Bot

The `examples/kalshi-trader/` directory dogfoods this framework:

```bash
cd examples/kalshi-trader
uv sync --extra dev
uv run pytest -xvs
```

This example demonstrates:
- Spec-driven development on a real financial system
- Domain-specific language (`CONTEXT.md`)
- Risk-first architecture (circuit breakers, position limits)
- Async-first design (httpx, websockets, aiosqlite)

## Development

```bash
# Clone
git clone https://github.com/yourname/agentic-sdlc.git
cd agentic-sdlc

# Install dependencies
uv sync --extra dev

# Run tests
uv run pytest -xvs

# Lint
uv run ruff check src/ tests/

# Type check
uv run mypy src/

# Format
uv run ruff format src/ tests/
```

## Contributing

1. Fork the repo
2. Create a feature branch (`issue-{n}-description`)
3. Run the pipeline on your own issue (`agentic-sdlc run --issue {n}`)
4. Submit a PR

## License

MIT
