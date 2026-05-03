#!/bin/bash
# Issue tracker library - GitHub Issues integration
# Thin wrapper around `gh` CLI

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"

# Check if gh is installed and authenticated
tracker_check() {
    if ! command -v gh &> /dev/null; then
        echo "ERROR: gh CLI not found. Install: https://cli.github.com/" >&2
        return 1
    fi
    
    if ! gh auth status &> /dev/null; then
        echo "ERROR: gh CLI not authenticated. Run: gh auth login" >&2
        return 1
    fi
    
    return 0
}

# List issues with a specific label
tracker_list_issues_by_label() {
    local label="${1:-ready-for-agent}"
    tracker_check || return 1
    
    gh issue list \
        --state open \
        --label "$label" \
        --json number \
        --jq '.[].number' 2>/dev/null
}

# List ready-for-agent issues
tracker_list_ready_issues() {
    tracker_list_issues_by_label "ready-for-agent"
}

# Get issue details
tracker_get_issue() {
    local issue="$1"
    tracker_check || return 1
    
    gh issue view "$issue" --json number,title,body,labels,state 2>/dev/null
}

# Add label to issue
tracker_label_issue() {
    local issue="$1"
    local label="$2"
    tracker_check || return 1
    
    # Remove old status labels first
    gh issue edit "$issue" \
        --remove-label "needs-triage,needs-info,ready-for-agent,ready-for-human,in-progress,done,failed" 2>/dev/null || true
    
    gh issue edit "$issue" --add-label "$label" 2>/dev/null || true
}

# Comment on issue
tracker_comment_issue() {
    local issue="$1"
    local body="$2"
    tracker_check || return 1
    
    gh issue comment "$issue" --body "$body" 2>/dev/null || true
}

# Create a new issue
tracker_create_issue() {
    local title="$1"
    local body="$2"
    local labels="${3:-needs-triage}"
    tracker_check || return 1
    
    gh issue create \
        --title "$title" \
        --body "$body" \
        --label "$labels" 2>/dev/null
}

# Close issue
tracker_close_issue() {
    local issue="$1"
    local comment="${2:-}"
    tracker_check || return 1
    
    if [[ -n "$comment" ]]; then
        gh issue comment "$issue" --body "$comment" 2>/dev/null || true
    fi
    
    gh issue close "$issue" 2>/dev/null || true
}
