#!/bin/bash
# Agentic SDLC Orchestrator for Kalshi Trader
# Chains Spec-Kit, Matt Pocock Skills, and Autoresearch into a unified pipeline
# Usage: ./sdlc-orchestrator.sh [issue-number]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="${SCRIPT_DIR}"
source "${PROJECT_ROOT}/.opencode/lib/state.sh"
source "${PROJECT_ROOT}/.opencode/lib/tracker.sh"
source "${PROJECT_ROOT}/.opencode/lib/failover.sh"

# Configuration
PHASE_DIR="${PROJECT_ROOT}/.opencode/phases"
LOG_DIR="${PROJECT_ROOT}/.opencode/logs"
mkdir -p "${LOG_DIR}"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log() { echo -e "${BLUE}[$(date +%H:%M:%S)]${NC} $*" | tee -a "${LOG_DIR}/orchestrator.log"; }
success() { echo -e "${GREEN}✓${NC} $*" | tee -a "${LOG_DIR}/orchestrator.log"; }
warn() { echo -e "${YELLOW}⚠${NC} $*" | tee -a "${LOG_DIR}/orchestrator.log"; }
error() { echo -e "${RED}✗${NC} $*" | tee -a "${LOG_DIR}/orchestrator.log"; }

usage() {
    echo "Agentic SDLC Orchestrator"
    echo ""
    echo "Usage:"
    echo "  $(basename "$0")              # Process all ready-for-agent issues"
    echo "  $(basename "$0") <issue>      # Process specific issue number"
    echo "  $(basename "$0") --help       # Show this help"
    echo ""
    echo "Environment:"
    echo "  HITL_MODE=1                  # Pause for human approval at gates"
    echo "  SKIP_OPTIMIZE=1              # Skip autoresearch phase"
    echo "  SKIP_VALIDATE=1              # Skip verify/fix-findings phase"
    echo "  MAX_RETRIES=3                # Max retries per phase (default: 3)"
    echo ""
    echo "Phases:"
    echo "  01-align        # Constitution + CONTEXT.md alignment"
    echo "  02-specify      # Create spec.md from issue"
    echo "  03-plan         # Create plan.md with tech stack"
    echo "  04-task         # Break plan into tasks/issues"
    echo "  05-implement    # Execute with TDD"
    echo "  06-optimize     # Run autoresearch (optional)"
    echo "  07-validate     # Verify + auto-fix findings"
    echo "  08-merge        # CI gate + PR creation"
    exit 0
}

# Parse arguments
ISSUE_NUMBER=""
while [[ $# -gt 0 ]]; do
    case $1 in
        --help|-h) usage ;;
        *) ISSUE_NUMBER="$1"; shift ;;
    esac
done

# Environment defaults
HITL_MODE="${HITL_MODE:-0}"
SKIP_OPTIMIZE="${SKIP_OPTIMIZE:-0}"
SKIP_VALIDATE="${SKIP_VALIDATE:-0}"
MAX_RETRIES="${MAX_RETRIES:-3}"

# Track overall state
CURRENT_ISSUE=""
CURRENT_PHASE=""
CURRENT_BRANCH=""
FAILED_PHASES=()

detect_ready_issues() {
    log "Detecting ready-for-agent issues..."
    local issues
    issues=$(tracker_list_ready_issues)
    if [[ -z "$issues" ]]; then
        warn "No ready-for-agent issues found"
        return 1
    fi
    echo "$issues"
}

run_phase() {
    local phase="$1"
    local phase_script="${PHASE_DIR}/${phase}.sh"
    
    if [[ ! -x "$phase_script" ]]; then
        error "Phase script not found or not executable: $phase_script"
        return 1
    fi
    
    CURRENT_PHASE="$phase"
    log "─────────────────────────────────────────"
    log "Phase: $phase"
    log "Issue: $CURRENT_ISSUE"
    log "Branch: ${CURRENT_BRANCH:-<not-created-yet>}"
    log "─────────────────────────────────────────"
    
    local attempt=0
    local exit_code=1
    
    while [[ $attempt -lt $MAX_RETRIES ]]; do
        attempt=$((attempt + 1))
        
        if $phase_script "$CURRENT_ISSUE" "$CURRENT_BRANCH"; then
            exit_code=0
            break
        else
            exit_code=$?
            warn "Phase $phase failed (attempt $attempt/$MAX_RETRIES)"
            
            if [[ $attempt -lt $MAX_RETRIES ]]; then
                local backoff=$((2 ** attempt))
                log "Retrying in ${backoff}s..."
                sleep $backoff
            fi
        fi
    done
    
    if [[ $exit_code -ne 0 ]]; then
        error "Phase $phase failed after $MAX_RETRIES attempts"
        FAILED_PHASES+=("$phase")
        
        # Attempt failover
        if failover_handle "$phase" "$CURRENT_ISSUE" "$CURRENT_BRANCH"; then
            log "Failover resolved phase $phase"
            return 0
        else
            error "Failover could not resolve phase $phase. Escalating."
            tracker_label_issue "$CURRENT_ISSUE" "needs-info"
            tracker_comment_issue "$CURRENT_ISSUE" "🚨 **Orchestrator Failure**
Phase: \`$phase\`
Branch: \`$CURRENT_BRANCH\`
Error: Failed after $MAX_RETRIES attempts + failover.
Needs human investigation."
            return 1
        fi
    fi
    
    success "Phase $phase complete"
    return 0
}

process_issue() {
    local issue="$1"
    CURRENT_ISSUE="$issue"
    FAILED_PHASES=()
    
    log "========================================="
    log "Processing Issue #$issue"
    log "========================================="
    
    # Mark as in-progress
    tracker_label_issue "$issue" "in-progress"
    
    # Run phases sequentially
    local phases=("01-align" "02-specify" "03-plan" "04-task" "05-implement")
    
    if [[ "$SKIP_OPTIMIZE" != "1" ]]; then
        phases+=("06-optimize")
    fi
    
    if [[ "$SKIP_VALIDATE" != "1" ]]; then
        phases+=("07-validate")
    fi
    
    phases+=("08-merge")
    
    local failed=0
    for phase in "${phases[@]}"; do
        if ! run_phase "$phase"; then
            failed=1
            break
        fi
    done
    
    if [[ $failed -eq 0 ]]; then
        success "Issue #$issue completed successfully"
        tracker_label_issue "$issue" "done"
        tracker_comment_issue "$issue" "✅ **Autonomous implementation complete**
All phases passed: ${phases[*]}"
    else
        error "Issue #$issue failed at phase: $CURRENT_PHASE"
        tracker_label_issue "$issue" "failed"
    fi
    
    log "========================================="
}

main() {
    log "Agentic SDLC Orchestrator starting..."
    log "Project: $PROJECT_ROOT"
    log "HITL Mode: $HITL_MODE"
    log "Skip Optimize: $SKIP_OPTIMIZE"
    log "Skip Validate: $SKIP_VALIDATE"
    log "Max Retries: $MAX_RETRIES"
    
    cd "$PROJECT_ROOT"
    
    # Ensure uv is available
    if ! command -v uv &> /dev/null; then
        error "uv not found in PATH. Install with: brew install uv"
        exit 1
    fi
    
    # Ensure git is clean-ish
    if [[ -n $(git status --porcelain 2>/dev/null) ]]; then
        warn "Working directory has uncommitted changes. Stashing..."
        git stash push -m "orchestrator-stash-$(date +%s)"
    fi
    
    local issues_to_process=()
    
    if [[ -n "$ISSUE_NUMBER" ]]; then
        issues_to_process+=("$ISSUE_NUMBER")
    else
        log "Scanning for ready-for-agent issues..."
        local ready_issues
        ready_issues=$(detect_ready_issues || true)
        if [[ -z "$ready_issues" ]]; then
            log "No work to do. Exiting."
            exit 0
        fi
        while IFS= read -r issue; do
            [[ -n "$issue" ]] && issues_to_process+=("$issue")
        done <<< "$ready_issues"
    fi
    
    log "Found ${#issues_to_process[@]} issue(s) to process"
    
    for issue in "${issues_to_process[@]}"; do
        process_issue "$issue"
    done
    
    log "Orchestrator complete. Processed ${#issues_to_process[@]} issue(s)."
    
    if [[ ${#FAILED_PHASES[@]} -gt 0 ]]; then
        error "Some phases failed: ${FAILED_PHASES[*]}"
        exit 1
    fi
    
    success "All issues processed successfully"
}

main "$@"
