# kalshi-trader

Agentic Kalshi prediction market trading bot.

## Quick Start

```bash
# Install dependencies
uv sync --extra dev

# Run tests
uv run pytest -xvs

# Run linting
uv run ruff check src/ tests/

# Run type checker
uv run mypy src/

# Start the bot
uv run python -m kalshi_trader
```

## Agentic SDLC

This project uses an autonomous development pipeline:

```
/sdlc-pipeline <issue>  # Run full pipeline on an issue
/speckit.constitution   # Update project principles
/speckit.specify        # Create spec
/speckit.plan           # Create plan
/speckit.tasks          # Generate tasks
/speckit.implement      # Execute implementation
/tdd                    # Test-driven development
/diagnose               # Debug failures
/autoresearch           # Optimize performance
/triage                 # Groom issues
```

## Architecture

```
src/kalshi_trader/
├── api/          # Kalshi REST API + WebSocket client
├── models/       # pydantic models
├── strategies/   # Trading strategies
├── risk/         # Risk management
├── execution/    # Order placement, fill tracking
└── config/       # Settings, env var parsing
```

## Domain Language

See [CONTEXT.md](CONTEXT.md) for the shared domain vocabulary.

## Governance

- Constitution: `.specify/memory/constitution.md`
- ADRs: `docs/adr/`
- Specs: `.specify/specs/<branch>/`
