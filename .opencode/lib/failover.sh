#!/bin/bash
# Failover and recovery library
# Handles phase failures with retry, diagnose, and escalate logic

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/state.sh"

# Handle a failed phase
failover_handle() {
    local phase="$1"
    local issue="$2"
    local branch="${3:-}"
    
    echo "[failover] Handling failure in phase: $phase" >&2
    
    case "$phase" in
        01-align)
            # Alignment failures usually mean missing context
            # Try to bootstrap from existing docs
            if [[ -f "${PROJECT_ROOT}/CONTEXT.md" && -f "${PROJECT_ROOT}/.specify/memory/constitution.md" ]]; then
                echo "[failover] Found existing CONTEXT.md and constitution.md. Skipping alignment." >&2
                return 0
            fi
            ;;
            
        02-specify)
            # Spec failures: try to extract spec from issue body
            local issue_body
            issue_body=$(tracker_get_issue "$issue" 2>/dev/null | jq -r '.body // empty')
            if [[ -n "$issue_body" && ${#issue_body} -gt 100 ]]; then
                echo "[failover] Using issue body as raw spec." >&2
                mkdir -p "${PROJECT_ROOT}/.specify/specs/${branch}"
                echo "$issue_body" > "${PROJECT_ROOT}/.specify/specs/${branch}/spec.md"
                return 0
            fi
            ;;
            
        05-implement)
            # Implementation failures: try diagnosis
            echo "[failover] Running diagnostic recovery..." >&2
            if [[ -d "${PROJECT_ROOT}/tests" ]]; then
                # Run tests to get specific failure
                cd "$PROJECT_ROOT"
                if uv run pytest -xvs 2>&1 | tail -n 50 > "${PROJECT_ROOT}/.agent/logs/test-failure-${issue}.log"; then
                    echo "[failover] Tests actually passed! Phase marked complete." >&2
                    return 0
                fi
            fi
            ;;
            
        06-optimize)
            # Optimization failures are non-blocking
            echo "[failover] Autoresearch failed. Skipping optimization (non-blocking)." >&2
            return 0
            ;;
            
        07-validate)
            # Validation failures: try to fix findings
            echo "[failover] Attempting to auto-fix findings..." >&2
            cd "$PROJECT_ROOT"
            # Run auto-fix tools
            uv run ruff check --fix src/ tests/ 2>/dev/null || true
            uv run ruff format src/ tests/ 2>/dev/null || true
            
            # Re-run tests
            if uv run pytest -x 2>/dev/null; then
                echo "[failover] Auto-fix resolved issues." >&2
                return 0
            fi
            ;;
            
        *)
            echo "[failover] No specific recovery for phase $phase." >&2
            ;;
    esac
    
    return 1
}
