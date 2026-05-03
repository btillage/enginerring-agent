#!/bin/bash
# Phase 01: Align
# Ensures constitution and CONTEXT.md exist and are up to date

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[01-align] Starting alignment phase..."

cd "$PROJECT_ROOT"

# Ensure constitution exists
if [[ ! -f ".specify/memory/constitution.md" ]]; then
    echo "[01-align] ERROR: Constitution missing. Run /speckit.constitution first."
    exit 1
fi

# Ensure CONTEXT.md exists
if [[ ! -f "CONTEXT.md" ]]; then
    echo "[01-align] WARNING: CONTEXT.md missing. Creating from template..."
    cat > CONTEXT.md << 'EOF'
# Domain Language

## Core Concepts

### Market
A prediction market on Kalshi.

### Contract
A tradable outcome within a Market.

### Order
A request to buy or sell a Contract.

### Position
The net quantity of a Contract held.

### Fill
A partial or complete execution of an Order.

### Settlement
The resolution of a Market.

## Example Dialogue

> "Our strategy places a Limit Order on the Yes Contract. After two Fills, our Position is +80."
EOF
fi

# Create branch if needed
if [[ -z "$BRANCH" ]]; then
    BRANCH="issue-${ISSUE}-$(date +%s)"
    git checkout -b "$BRANCH" 2>/dev/null || git checkout "$BRANCH"
    echo "[01-align] Created branch: $BRANCH"
else
    git checkout "$BRANCH" 2>/dev/null || true
fi

state_save "$ISSUE" "01-align" "$BRANCH" "complete"
echo "[01-align] Alignment complete. Branch: $BRANCH"
exit 0
