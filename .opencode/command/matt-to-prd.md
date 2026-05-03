# To PRD - Synthesize Product Requirements

Run this command when you want to turn a conversation or idea into a structured PRD.

## When to Use

- After brainstorming a new feature
- After a `/grill-with-docs` session
- When you have enough context to write a spec but need structure

## Output

Creates a GitHub issue with the following structure:

```markdown
## Problem Statement
<What problem does this solve?>

## Solution
<High-level approach>

## User Stories
- As a trader, I want X so that Y
- As a developer, I want X so that Y

## Implementation Decisions
- <Decision 1> because <reason>
- <Decision 2> because <reason>

## Testing Decisions
- <How will we verify this works?>

## Out of Scope
- <What is explicitly NOT included?>

## Acceptance Criteria
- [ ] <criterion 1>
- [ ] <criterion 2>
```

## Process

1. Synthesize the current conversation context into the PRD structure
2. Use `CONTEXT.md` vocabulary for all terms
3. Create the issue:

```bash
gh issue create --title "PRD: <feature name>" \
  --body "<prd content>" \
  --label "needs-triage"
```

4. The issue will be picked up by `/triage` and moved through the state machine

## Rules

- Be specific. "Improve performance" → "Reduce order placement latency from 200ms to <50ms"
- Define done. Every PRD must have measurable acceptance criteria.
- State assumptions. What are you taking for granted?
- Flag risks. What could make this fail?
