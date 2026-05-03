#!/bin/bash
# Phase 05: Implement
# Executes tasks with TDD

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[05-implement] Starting implementation phase..."

cd "$PROJECT_ROOT"

SPEC_DIR=".specify/specs/${BRANCH}"

if [[ ! -f "${SPEC_DIR}/tasks.md" ]]; then
    echo "[05-implement] ERROR: tasks.md not found. Run phase 04 first."
    exit 1
fi

# Ensure we're on the right branch
git checkout "$BRANCH" 2>/dev/null || true

# Check task completion
COMPLETION=$(state_task_completion "$BRANCH")
echo "[05-implement] Task completion: $COMPLETION"

# Run tests to establish baseline
echo "[05-implement] Running test baseline..."
if uv run pytest -x 2>/dev/null; then
    echo "[05-implement] Tests passing. Implementation may be complete."
else
    echo "[05-implement] Tests failing or no tests yet. Implementation needed."
fi

# Check if implementation is done (all tasks checked)
DONE=$(echo "$COMPLETION" | cut -d'/' -f1)
TOTAL=$(echo "$COMPLETION" | cut -d'/' -f2)

if [[ "$DONE" == "$TOTAL" && "$TOTAL" != "0" ]]; then
    echo "[05-implement] All tasks complete."
    state_save "$ISSUE" "05-implement" "$BRANCH" "complete"
    exit 0
fi

echo "[05-implement] Implementation incomplete. Run /speckit.implement or /tdd to continue."
echo "[05-implement] Tasks: $COMPLETION"
exit 1
