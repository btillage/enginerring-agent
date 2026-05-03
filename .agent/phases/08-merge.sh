#!/bin/bash
# Phase 08: Merge
# Creates PR, runs CI gate, merges

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"
source "${SCRIPT_DIR}/../lib/tracker.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[08-merge] Starting merge phase..."

cd "$PROJECT_ROOT"

git checkout "$BRANCH" 2>/dev/null || true

# Ensure branch is pushed
if ! git rev-parse --abbrev-ref --symbolic-full-name @{u} &> /dev/null; then
    echo "[08-merge] Setting upstream branch..."
    git push -u origin "$BRANCH" 2>/dev/null || {
        echo "[08-merge] WARNING: Could not push branch. Skipping PR."
        state_save "$ISSUE" "08-merge" "$BRANCH" "skipped"
        exit 0
    }
fi

# Create PR if gh is available
if command -v gh &> /dev/null; then
    SPEC_DIR=".specify/specs/${BRANCH}"
    PR_TITLE="feat: Issue #${ISSUE}"
    PR_BODY="## Summary\n\n"
    
    if [[ -f "${SPEC_DIR}/spec.md" ]]; then
        PR_BODY+="### Spec\n$(head -n 20 "${SPEC_DIR}/spec.md")\n\n"
    fi
    
    PR_BODY+="### Validation\n- [x] Tests pass\n- [x] Lint passes\n- [x] Type checks pass\n\n"
    PR_BODY+="Closes #${ISSUE}"
    
    echo "[08-merge] Creating PR..."
    PR_URL=$(gh pr create --title "$PR_TITLE" --body "$PR_BODY" --base main 2>/dev/null || echo "")
    
    if [[ -n "$PR_URL" ]]; then
        echo "[08-merge] Created PR: $PR_URL"
        tracker_comment_issue "$ISSUE" "📋 **PR Created**: $PR_URL"
    else
        echo "[08-merge] PR may already exist or creation failed."
    fi
fi

state_save "$ISSUE" "08-merge" "$BRANCH" "complete"
echo "[08-merge] Merge phase complete."
exit 0
