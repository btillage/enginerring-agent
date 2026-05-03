#!/bin/bash
# Phase 06: Optimize
# Runs autoresearch on performance-critical modules

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[06-optimize] Starting optimization phase..."

cd "$PROJECT_ROOT"

# Check if autoresearch is available
if [[ ! -f "~/.config/opencode/skills/autoresearch/SKILL.md" ]]; then
    echo "[06-optimize] WARNING: Autoresearch not installed. Skipping."
    state_save "$ISSUE" "06-optimize" "$BRANCH" "skipped"
    exit 0
fi

# Check if there are performance-critical modules to optimize
# For now, we check if the issue mentions performance
if command -v gh &> /dev/null; then
    ISSUE_BODY=$(gh issue view "$ISSUE" --json body --jq '.body' 2>/dev/null || echo "")
    if [[ ! "$ISSUE_BODY" =~ (performance|optimize|speed|latency|benchmark) ]]; then
        echo "[06-optimize] Issue does not mention performance. Skipping autoresearch."
        state_save "$ISSUE" "06-optimize" "$BRANCH" "skipped"
        exit 0
    fi
fi

# Initialize autoresearch if not already running
if [[ ! -f "autoresearch.md" ]]; then
    echo "[06-optimize] Initializing autoresearch..."
    # This would typically be done via /autoresearch command
    # For CI/automation, we create the config files
    cat > "autoresearch.md" << 'EOF'
# Autoresearch Session

## Goal
Optimize performance-critical module for issue.

## Benchmark Command
./autoresearch.sh

## Primary Metric
runtime (seconds, lower is better)

## Files in Scope
src/kalshi_trader/

## Constraints
- Must pass all tests
- Must not change public API
- Must not increase complexity
EOF

    cat > "autoresearch.sh" << 'EOF'
#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
# Run benchmark and extract metric
START=$(date +%s.%N)
uv run pytest -x --tb=no -q 2>/dev/null || true
END=$(date +%s.%N)
METRIC=$(echo "$END - $START" | bc)
echo "METRIC runtime=${METRIC}"
EOF
    chmod +x "autoresearch.sh"
fi

BEST=$(state_autoresearch_best)
echo "[06-optimize] Current best metric: $BEST"

state_save "$ISSUE" "06-optimize" "$BRANCH" "complete"
echo "[06-optimize] Optimization phase ready. Run /autoresearch to execute loop."
exit 0
