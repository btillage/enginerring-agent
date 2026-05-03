# To Issues - Break Plan into Vertical Slices

Run this command after `/speckit.plan` to break the plan into independently-grabbable GitHub issues.

## Context

Read before starting:
- `.specify/specs/<current-branch>/plan.md`
- `.specify/specs/<current-branch>/spec.md`
- `CONTEXT.md` - use domain vocabulary in issue titles

## Rules

### Vertical Slices Only

Each issue must be a **tracer bullet** - a thin vertical slice that cuts through ALL layers:

```
✓ GOOD: "Place limit order and track position"
  - Includes: API client call, order validation, position update, persistence, tests

✗ BAD: "Create Order model"
  - Only one layer (models), not demoable on its own
```

### AFK vs HITL

Label each slice:
- **AFK**: Can be implemented autonomously. Clear acceptance criteria, no design decisions.
- **HITL**: Requires human judgment. Architectural choices, API design, business logic.

Prefer AFK. If a slice is HITL, break it into smaller AFK slices + one HITL decision issue.

## Process

1. Read the plan and spec
2. Draft 3-7 vertical slices
3. For each slice, specify:
   - **Title**: Short, using domain language
   - **Type**: AFK / HITL
   - **Blocked by**: Which slices must complete first
   - **Stories covered**: Which user stories this addresses
   - **Acceptance criteria**: How to verify it's done

4. Create GitHub issues:

```bash
gh issue create --title "feat: <slice title>" \
  --body "## Acceptance Criteria
- [ ] <criterion 1>
- [ ] <criterion 2>

## Context
Part of <plan reference>

## Type
AFK / HITL
" \
  --label "needs-triage"
```

5. Update `tasks.md` to reference the new issues

## Example Output

```
1. **Bootstrap Kalshi API client** (AFK)
   - Blocked by: None
   - Stories: Connect to exchange
   - Criteria: HTTP client authenticates, handles 401/429, retries

2. **Implement order placement with risk checks** (AFK)
   - Blocked by: #1
   - Stories: Place orders safely
   - Criteria: Order validated against max position, placed via API, fill tracked

3. **Design position accounting model** (HITL)
   - Blocked by: None
   - Stories: Track PnL
   - Criteria: ADR approved, model handles partial fills, fees
```
