# Grill With Docs - Deep Alignment Session

Run this command before starting any significant feature. Ensures shared understanding and updates domain documentation.

## Purpose

The most common failure mode in software development is misalignment. This command:

1. Asks you detailed questions about what you're building
2. Challenges assumptions against existing domain model
3. Updates `CONTEXT.md` with new or refined terms
4. Creates ADRs for hard-to-explain decisions

## Process

### Step 1: Read Existing Context

Before asking questions, read:
- `CONTEXT.md` - current domain language
- `docs/adr/` - past architectural decisions
- `.specify/memory/constitution.md` - project principles

### Step 2: Ask Questions

Ask 5-10 questions, one at a time. Focus on:

- **Ambiguity**: "You said X - do you mean Y or Z?"
- **Edge cases**: "What happens when...?"
- **Scope**: "Is this in or out of scope?"
- **Trade-offs**: "Do you prefer speed or correctness here?"
- **Dependencies**: "Does this depend on feature X?"

Example questions for a trading bot:

1. "What types of Markets will we trade? All markets or filtered by category?"
2. "How do we handle Kalshi API downtime? Pause trading or fail open?"
3. "What is the maximum Position size we're comfortable with?"
4. "Do we need real-time PnL tracking, or is end-of-day sufficient?"
5. "Should strategies be hot-swappable at runtime, or require restart?"

### Step 3: Update CONTEXT.md

After each answer, update `CONTEXT.md`:

- Add new terms with definitions
- Refine existing terms
- Mark ambiguities as resolved
- Add example dialogue showing terms in use

### Step 4: Create ADRs

If a decision is:
- Hard to reverse
- Surprising without context
- Result of a real trade-off

Create `docs/adr/NNNN-decision-name.md`:

```markdown
# NNNN. Decision Title

## Context
<What is the problem we're solving?>

## Decision
<What did we decide?>

## Consequences
- <Positive consequence>
- <Negative consequence>
- <Risk>
```

### Step 5: Summarize

Produce a summary document:

```markdown
## Alignment Summary

### What we're building
<one paragraph>

### Key decisions
- <Decision 1>
- <Decision 2>

### New domain terms
- <Term>: <Definition>

### Out of scope
- <Item 1>
- <Item 2>

### Next step
<Run /speckit.specify or /to-prd>
```

## When to Stop

Stop when:
- All branches of the decision tree are resolved
- The user says "I don't know" to 3 consecutive questions
- You've asked 15+ questions (diminishing returns)

## Rules

- One question at a time. Wait for the answer.
- Use CONTEXT.md vocabulary in your questions.
- Challenge contradictions with existing ADRs.
- Never assume. Always confirm.
