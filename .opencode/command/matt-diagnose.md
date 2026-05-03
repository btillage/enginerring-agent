# Diagnose - Disciplined Debugging

Run this command when a test fails, CI breaks, or the bot behaves unexpectedly.

## Pre-Flight Check

Before debugging, ensure you have a deterministic pass/fail signal:

```bash
uv run pytest -xvs tests/path/to/test_file.py::test_name
```

If you cannot build a deterministic reproduction, STOP and ask explicitly:
> "I cannot reproduce this deterministically. The failure depends on X. How should I proceed?"

## The Loop

### Phase 1: Reproduce

- Run the failing test 3 times. Is it flaky?
- Minimize the reproduction: smallest input, fewest steps
- Record the exact error message and stack trace

### Phase 2: Hypothesize

Generate 3-5 ranked hypotheses:

1. **[Most likely]** <specific mechanism that could cause this>
2. **[Possible]** <alternative mechanism>
3. **[Edge case]** <weird interaction>
4. **[External]** <dependency, environment, timing>
5. **[Unknown]** <I need more data>

### Phase 3: Instrument

Add targeted logging or assertions to validate your top hypothesis:

```python
import structlog
logger = structlog.get_logger()

# Add inside the suspect function
logger.debug("checkpoint", var_name=var_value, state=obj.state)
```

Run the test. Did the instrumentation confirm or reject the hypothesis?

### Phase 4: Fix + Regression Test

- Apply the minimal fix
- Run the reproduction - it should pass
- Write a regression test that would have caught this bug
- Run the full test suite to check for regressions

### Phase 5: Cleanup

- Remove instrumentation logging
- Ensure commit is atomic: fix + regression test in one commit
- Document in `docs/adr/` if the fix reveals an architectural issue

## Escalation Rules

Escalate to human (comment on issue with findings) if:
- The bug requires a design change (ADR-level decision)
- The bug is in a third-party library
- You cannot reproduce after 3 attempts
- The fix would require changes to 5+ files (suggests systemic issue)

## Tools

```bash
# Run single test with max verbosity
uv run pytest -xvs tests/unit/test_module.py::test_name

# Run with logging visible
uv run pytest -xvs --log-cli-level=DEBUG tests/unit/test_module.py

# Profile a slow test
uv run pytest --durations=10 tests/unit/test_module.py
```
