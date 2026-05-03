#!/bin/bash
# Phase 07: Validate
# Runs verify, fix-findings, lint, type-check, tests

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/../lib/state.sh"

ISSUE="${1:-}"
BRANCH="${2:-}"

echo "[07-validate] Starting validation phase..."

cd "$PROJECT_ROOT"

git checkout "$BRANCH" 2>/dev/null || true

VALIDATION_ERRORS=0

# 1. Linting
echo "[07-validate] Running ruff check..."
if uv run ruff check src/ tests/ 2>/dev/null; then
    echo "[07-validate] ✓ Linting passed"
else
    echo "[07-validate] ✗ Linting failed"
    VALIDATION_ERRORS=$((VALIDATION_ERRORS + 1))
fi

# 2. Formatting
echo "[07-validate] Running ruff format check..."
if uv run ruff format --check src/ tests/ 2>/dev/null; then
    echo "[07-validate] ✓ Formatting passed"
else
    echo "[07-validate] ⚠ Formatting issues detected. Auto-fixing..."
    uv run ruff format src/ tests/ 2>/dev/null || true
fi

# 3. Type checking
echo "[07-validate] Running mypy..."
if uv run mypy src/ 2>/dev/null; then
    echo "[07-validate] ✓ Type checking passed"
else
    echo "[07-validate] ✗ Type checking failed"
    VALIDATION_ERRORS=$((VALIDATION_ERRORS + 1))
fi

# 4. Tests
echo "[07-validate] Running tests..."
if uv run pytest -x 2>/dev/null; then
    echo "[07-validate] ✓ Tests passed"
else
    echo "[07-validate] ✗ Tests failed"
    VALIDATION_ERRORS=$((VALIDATION_ERRORS + 1))
fi

# 5. Check for uncommitted changes
echo "[07-validate] Checking git status..."
if [[ -z $(git status --porcelain 2>/dev/null) ]]; then
    echo "[07-validate] ✓ Working directory clean"
else
    echo "[07-validate] ⚠ Uncommitted changes detected"
    git add -A
    git commit -m "chore: validation fixes for issue #${ISSUE}" 2>/dev/null || true
fi

state_save "$ISSUE" "07-validate" "$BRANCH" "complete"

if [[ $VALIDATION_ERRORS -eq 0 ]]; then
    echo "[07-validate] All validations passed."
    exit 0
else
    echo "[07-validate] $VALIDATION_ERRORS validation(s) failed."
    exit 1
fi
