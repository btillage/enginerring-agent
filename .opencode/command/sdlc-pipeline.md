# SDLC Pipeline - Run Full Agentic Pipeline

Run this command to execute the complete agentic SDLC pipeline for a `ready-for-agent` issue.

## Usage

```
/sdlc-pipeline <issue-number>
/sdlc-pipeline           # Process all ready-for-agent issues
```

## Pipeline Phases

```
01-align → 02-specify → 03-plan → 04-task → 05-implement → 06-optimize → 07-validate → 08-merge
```

## Phase Details

### 01: Align
- Ensure `CONTEXT.md` and constitution are current
- Create feature branch: `issue-<number>-<timestamp>`

### 02: Specify
- Read issue body
- Create `.specify/specs/<branch>/spec.md`
- If spec is unclear, run `/grill-with-docs` first

### 03: Plan
- Create `.specify/specs/<branch>/plan.md`
- Define data model, API contracts, testing strategy

### 04: Task
- Break plan into vertical slices
- Create child issues (optional)
- Generate `tasks.md`

### 05: Implement
- **CRITICAL**: Use `/tdd` for every behavioral change
- Red → Green → Refactor for each task
- Commit after each vertical slice
- Update `tasks.md` as tasks complete

### 06: Optimize
- If issue mentions performance, run `/autoresearch`
- Otherwise skip

### 07: Validate
- Run `uv run ruff check src/ tests/`
- Run `uv run mypy src/`
- Run `uv run pytest -x`
- Auto-fix what you can
- Commit fixes

### 08: Merge
- Push branch to origin
- Create PR with spec summary
- Link PR to issue

## Failure Handling

If any phase fails:
1. Retry up to 3 times with exponential backoff
2. If still failing, run `/diagnose`
3. If `/diagnose` cannot fix, label issue `needs-info` and comment with findings
4. Continue to next issue

## Environment Variables

```bash
export HITL_MODE=1        # Pause for approval at spec and merge gates
export SKIP_OPTIMIZE=1    # Skip autoresearch
export SKIP_VALIDATE=1    # Skip verify/fix-findings
export MAX_RETRIES=3      # Max retries per phase
```

## HITL Gates

When `HITL_MODE=1`, pause and ask for approval:

1. **After Specify**: "Spec created. Approve to proceed to planning?"
2. **After Plan**: "Plan created. Approve to proceed to implementation?"
3. **Before Merge**: "Implementation complete. Approve to create PR?"

## Rules

- One issue at a time
- Never skip tests
- Use `CONTEXT.md` vocabulary in all output
- Respect ADRs
- If stuck for >5 minutes, escalate
