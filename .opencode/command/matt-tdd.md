# TDD - Test-Driven Development

Run this command when implementing a feature or fixing a bug. Follows red-green-refactor with vertical slices.

## Context

Read before starting:
- `CONTEXT.md` - domain vocabulary for test naming
- `docs/adr/` - architectural decisions in the area you're touching
- `.specify/specs/<current-branch>/spec.md` - what you're building
- `.specify/specs/<current-branch>/plan.md` - how to build it

## Philosophy

**Tests verify behavior through public interfaces, not implementation details.** Code can change entirely; tests shouldn't.

**Vertical slices only.** One test → one implementation → repeat. NEVER write all tests first (horizontal slicing).

```
WRONG:
  RED:   test1, test2, test3
  GREEN: impl1, impl2, impl3

RIGHT:
  RED→GREEN: test1→impl1
  RED→GREEN: test2→impl2
  RED→GREEN: test3→impl3
```

## Workflow

### 1. Plan (30 seconds)

- Which public interface are you testing?
- What is the smallest behavior you can verify?
- Name the test using domain language from CONTEXT.md

### 2. RED - Write one failing test

```python
# Example naming: test_<behavior>_<condition>
async def test_order_fill_updates_position_when_partial_fill():
    # Arrange
    position = Position(contract="KXWAR-YES", qty=0)
    fill = Fill(order_id="123", contract="KXWAR-YES", qty=5, price=0.52)
    
    # Act
    position.apply_fill(fill)
    
    # Assert
    assert position.qty == 5
```

Rules:
- One assertion per test (ok: 2-3 related assertions)
- No mocks of internal collaborators (use real objects, fakes, or record/replay)
- Test through public APIs only
- Use `pytest-asyncio` for async code

### 3. GREEN - Make it pass (minimal code)

Write the smallest amount of code to pass the test. Copy-paste from spec if needed. Hard-code if needed. Just pass.

### 4. REFACTOR - Clean up

- Remove duplication
- Improve names using CONTEXT.md vocabulary
- Ensure type hints are correct
- Run `uv run ruff check` and `uv run ruff format`

### 5. Commit

```bash
git add -A
git commit -m "feat: <behavior> for <issue>

- <test description>
- <implementation description>

Closes <task-in-tasks.md>"
```

### 6. Repeat

Pick the next smallest behavior. Loop until the slice is complete.

## Mocking Guidelines

- **Prefer fakes** over mocks for external dependencies (Kalshi API, DB)
- **Record/replay** for HTTP responses (use `respx` for httpx)
- **Never mock** internal collaborators - test through real integration
- If you must mock, mock at the system boundary (network, filesystem)

## Anti-Patterns

- ❌ Testing private methods
- ❌ Asserting on call counts
- ❌ Mocking the unit under test
- ❌ Testing data structures instead of behavior
- ❌ Horizontal slicing (all tests first)

## Done When

- [ ] All new behavior has tests
- [ ] All tests pass (`uv run pytest -x`)
- [ ] Lint passes (`uv run ruff check`)
- [ ] Types pass (`uv run mypy`)
- [ ] One commit per vertical slice
