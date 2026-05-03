#!/bin/bash
# Phase 03: Plan
# Creates plan.md from spec.md

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[03-plan] Starting planning phase..."

cd "$PROJECT_ROOT"

SPEC_DIR=".specify/specs/${BRANCH}"

if [[ ! -f "${SPEC_DIR}/spec.md" ]]; then
    echo "[03-plan] ERROR: spec.md not found. Run phase 02 first."
    exit 1
fi

# If plan.md already exists, skip
if [[ -f "${SPEC_DIR}/plan.md" ]]; then
    echo "[03-plan] plan.md already exists. Skipping."
    state_save "$ISSUE" "03-plan" "$BRANCH" "complete"
    exit 0
fi

# Create a basic plan template from the spec
cat > "${SPEC_DIR}/plan.md" << 'EOF'
# Implementation Plan

## Tech Stack
- Python 3.12+ with asyncio
- httpx for HTTP, websockets for WebSocket
- pydantic for data validation
- pytest + pytest-asyncio for testing
- aiosqlite for persistence

## Architecture
<!-- Describe modules, data flow, interfaces -->

## Data Model
<!-- Key entities and relationships -->

## API Contracts
<!-- Internal and external interfaces -->

## Testing Strategy
- Unit tests for business logic
- Integration tests for API clients
- Property-based tests for risk calculations

## Implementation Order
<!-- Numbered list of components to build -->

## Risks & Mitigations
<!-- What could go wrong and how to handle it -->

---
Auto-generated. Run /speckit.plan to refine.
EOF

echo "[03-plan] Created plan.md template."
state_save "$ISSUE" "03-plan" "$BRANCH" "complete"
exit 0
