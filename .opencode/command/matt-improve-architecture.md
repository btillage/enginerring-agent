# Improve Codebase Architecture

Run this command weekly or when the codebase feels complex. Surfaces architectural friction and proposes refactors.

## Context

Read before starting:
- `CONTEXT.md` - domain language
- `docs/adr/` - architectural history
- `.specify/memory/constitution.md` - principles (especially "Simplicity Scales")

## Process

### Step 1: Explore

Use the explore tool to understand the codebase:

```bash
# Module sizes
find src/ -name "*.py" | xargs wc -l | sort -n

# Import graph
find src/ -name "*.py" -exec grep -h "^from \|^import " {} + | sort | uniq -c | sort -rn | head -20

# Test coverage gaps
uv run pytest --cov=src/ --cov-report=term-missing 2>/dev/null || echo "pytest-cov not installed"
```

### Step 2: Detect Friction

Look for:

1. **Shallow modules**: Large files with many responsibilities
2. **Wide interfaces**: Functions with 5+ parameters
3. **Deep call stacks**: A→B→C→D→E for simple operations
4. **Shared mutable state**: Variables modified by multiple modules
5. **Missing abstractions**: Repeated code patterns
6. **ADR violations**: Code contradicts documented decisions
7. **Context drift**: Variable names don't match CONTEXT.md

### Step 3: Rank Candidates

For each issue, score 1-10:
- **Impact**: How much does this slow us down?
- **Effort**: How hard to fix?
- **Risk**: Could this break something?

Rank by Impact/Effort ratio.

### Step 4: Propose Refactors

For the top 3 candidates, write a brief proposal:

```markdown
## Refactor Proposal: <name>

### Problem
<What's wrong?>

### Current State
<Specific files, functions, lines>

### Proposed Change
<What should it look like?>

### Rationale
<Why is this better? Reference CONTEXT.md terms.>

### Effort
<Small/Medium/Large>

### Risk
<What could go wrong?>
```

### Step 5: Create Issues

Create GitHub issues for approved refactors:

```bash
gh issue create --title "refactor: <name>" \
  --body "<proposal>" \
  --label "needs-triage,architecture"
```

## Rules

- Never refactor without tests covering the area
- One refactor per issue
- Prefer deepening (better abstraction) over splitting (more files)
- If a module is <100 lines, it's probably fine
- If a function is <20 lines, it's probably fine
