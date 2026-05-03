# SDLC Pipeline - Run Full Agentic Pipeline

Run this command to execute the complete agentic SDLC pipeline for a `ready-for-agent` issue.

## Usage

```
/sdlc-pipeline <issue>              # Process specific issue
/sdlc-pipeline --all                # Process all ready-for-agent issues
```

Or via CLI:
```bash
agentic-sdlc run --issue 42
agentic-sdlc run --all
```

## Pipeline Phases

```
01-align → 02-specify → 03-plan → 04-task → 05-implement → 06-optimize → 07-validate → 08-merge
```

## Python API

```python
from agentic_sdlc import Orchestrator

orch = Orchestrator()
orch.process_issue(42)
```

## Environment Variables

```bash
export HITL_MODE=1        # Pause for approval at gates
export SKIP_OPTIMIZE=1    # Skip autoresearch phase
export SKIP_VALIDATE=1    # Skip verify/fix-findings phase
export MAX_RETRIES=3      # Max retries per phase
```

## Rules

- One issue at a time
- Never skip tests
- Use `CONTEXT.md` vocabulary in all output
- Respect ADRs
- If stuck for >5 minutes, escalate
