#!/bin/bash
# Phase 04: Task
# Breaks plan into tasks and creates GitHub issues

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"
source "${SCRIPT_DIR}/../lib/tracker.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[04-task] Starting task decomposition..."

cd "$PROJECT_ROOT"

SPEC_DIR=".specify/specs/${BRANCH}"

if [[ ! -f "${SPEC_DIR}/plan.md" ]]; then
    echo "[04-task] ERROR: plan.md not found. Run phase 03 first."
    exit 1
fi

# If tasks.md already exists, skip
if [[ -f "${SPEC_DIR}/tasks.md" ]]; then
    echo "[04-task] tasks.md already exists. Skipping."
    state_save "$ISSUE" "04-task" "$BRANCH" "complete"
    exit 0
fi

# Create tasks.md from plan
cat > "${SPEC_DIR}/tasks.md" << 'EOF'
# Tasks

## Phase 1: Foundation
- [ ] Set up module structure
- [ ] Define pydantic models
- [ ] Write unit tests for models

## Phase 2: Implementation
- [ ] Implement core logic
- [ ] Implement API client
- [ ] Add error handling

## Phase 3: Integration
- [ ] Wire components together
- [ ] Integration tests
- [ ] Performance baseline

## Phase 4: Validation
- [ ] All tests pass
- [ ] Type checking passes
- [ ] Linting passes

---
Auto-generated. Run /to-issues or /speckit.tasks to refine.
EOF

echo "[04-task] Created tasks.md."

# Create child issues for major tasks (optional, if gh is available)
if command -v gh &> /dev/null; then
    echo "[04-task] Creating child issues..."
    # This is a stub - in full implementation, would parse tasks.md and create issues
    echo "[04-task] Child issue creation skipped (run /to-issues for full decomposition)."
fi

state_save "$ISSUE" "04-task" "$BRANCH" "complete"
exit 0
