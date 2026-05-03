# Triage - Groom Issues Through State Machine

Run this command to process unlabeled or `needs-triage` issues and move them to the correct state.

## States

```
needs-triage → needs-info → ready-for-agent
           ↘  ready-for-human
           ↘  wontfix
```

## Process

### Step 1: List Untriaged Issues

```bash
gh issue list --state open --label "needs-triage" --json number,title,body,labels
```

### Step 2: Evaluate Each Issue

For each issue, determine:

**Is it fully specified?**
- Clear title and description? ✓
- Acceptance criteria present? ✓
- No ambiguous requirements? ✓

**Is it safe for an agent?**
- No business decisions needed? ✓
- No architectural uncertainty? ✓
- No external dependencies blocking it? ✓

**Does it need human judgment?**
- Design review required? → ready-for-human
- Security implications? → ready-for-human
- Budget/contract questions? → ready-for-human

### Step 3: Move to Correct State

```bash
# Ready for autonomous implementation
gh issue edit <number> --remove-label "needs-triage" --add-label "ready-for-agent"

# Needs more info from reporter
gh issue edit <number> --remove-label "needs-triage" --add-label "needs-info"

# Requires human decision
gh issue edit <number> --remove-label "needs-triage" --add-label "ready-for-human"

# Out of scope
gh issue edit <number> --remove-label "needs-triage" --add-label "wontfix"
gh issue close <number> --comment "Out of scope. See <reason>."
```

### Step 4: Post Agent Brief (for ready-for-agent)

For issues moving to `ready-for-agent`, add a structured brief:

```markdown
## Agent Brief

### Objective
<one sentence>

### Context
<relevant CONTEXT.md terms>

### Acceptance Criteria
- [ ] <criterion 1>
- [ ] <criterion 2>

### Constraints
- <constraint 1>
- <constraint 2>

### Related ADRs
- <ADR reference>

### Test Strategy
<unit vs integration, mocking approach>
```

## Automation

This command can run autonomously in CI:

```bash
# Cron: daily at 9am
0 9 * * * cd /repo && .agent/phases/04-task.sh
```

## Rules

- When in doubt, label `needs-info`
- Never label `ready-for-agent` if the issue mentions "design", "architecture", or "decide"
- Always comment when closing as `wontfix`
- Update labels atomically (remove old, add new)
