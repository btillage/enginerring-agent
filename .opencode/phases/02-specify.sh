#!/bin/bash
# Phase 02: Specify
# Creates spec.md from the issue

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[02-specify] Starting specification phase..."

cd "$PROJECT_ROOT"

SPEC_DIR=".specify/specs/${BRANCH}"
mkdir -p "$SPEC_DIR"

# If spec.md already exists, skip
if [[ -f "${SPEC_DIR}/spec.md" ]]; then
    echo "[02-specify] spec.md already exists. Skipping."
    state_save "$ISSUE" "02-specify" "$BRANCH" "complete"
    exit 0
fi

# Check if we can extract spec from issue
if command -v gh &> /dev/null; then
    echo "[02-specify] Fetching issue #$ISSUE..."
    ISSUE_JSON=$(gh issue view "$ISSUE" --json title,body 2>/dev/null || echo '{}')
    ISSUE_TITLE=$(echo "$ISSUE_JSON" | jq -r '.title // empty')
    ISSUE_BODY=$(echo "$ISSUE_JSON" | jq -r '.body // empty')
    
    if [[ -n "$ISSUE_TITLE" && -n "$ISSUE_BODY" ]]; then
        cat > "${SPEC_DIR}/spec.md" << EOF
# Spec: ${ISSUE_TITLE}

## Source
GitHub Issue #${ISSUE}

## Description
${ISSUE_BODY}

## Acceptance Criteria
- [ ] Feature is implemented according to description
- [ ] Tests cover all acceptance paths
- [ ] No regressions in existing functionality
- [ ] Documentation updated (if applicable)

## Notes
Auto-generated from issue #${ISSUE}. Run /speckit.specify to refine.
EOF
        echo "[02-specify] Created spec.md from issue body."
        state_save "$ISSUE" "02-specify" "$BRANCH" "complete"
        exit 0
    fi
fi

echo "[02-specify] No spec found. Run /speckit.specify to create one."
exit 1
