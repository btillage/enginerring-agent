#!/bin/bash
# State management library for the orchestrator
# Parses spec-kit artifacts and tracks pipeline state

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
SPEC_DIR="${PROJECT_ROOT}/.specify/specs"

# Get the current feature branch from issue number
state_get_branch() {
    local issue="$1"
    # Try to find existing branch for this issue
    git branch -a --list "*issue-${issue}-*" "*feature-${issue}-*" 2>/dev/null | head -1 | sed 's/^[* ]*//'
}

# Get the spec directory for current branch
state_get_spec_dir() {
    local branch="$1"
    # Specs are stored in .specify/specs/<branch-name>/
    echo "${SPEC_DIR}/${branch}"
}

# Check if spec.md exists
state_has_spec() {
    local branch="$1"
    [[ -f "${SPEC_DIR}/${branch}/spec.md" ]]
}

# Check if plan.md exists
state_has_plan() {
    local branch="$1"
    [[ -f "${SPEC_DIR}/${branch}/plan.md" ]]
}

# Check if tasks.md exists
state_has_tasks() {
    local branch="$1"
    [[ -f "${SPEC_DIR}/${branch}/tasks.md" ]]
}

# Get task completion status from tasks.md
state_task_completion() {
    local branch="$1"
    local tasks_file="${SPEC_DIR}/${branch}/tasks.md"
    if [[ ! -f "$tasks_file" ]]; then
        echo "0/0"
        return
    fi
    
    local total
    total=$(grep -c '^\s*-\s*\[.\]' "$tasks_file" 2>/dev/null || echo 0)
    local done
    done=$(grep -c '^\s*-\s*\[x\]' "$tasks_file" 2>/dev/null || echo 0)
    
    if [[ "$total" -eq 0 ]]; then
        echo "0/0"
    else
        echo "${done}/${total}"
    fi
}

# Get autoresearch best metric
state_autoresearch_best() {
    local jsonl="${PROJECT_ROOT}/autoresearch.jsonl"
    if [[ ! -f "$jsonl" ]]; then
        echo "N/A"
        return
    fi
    
    # Parse the best metric from the current segment
    python3 -c "
import json, sys
try:
    with open('$jsonl') as f:
        lines = [json.loads(l) for l in f if l.strip()]
    if not lines:
        sys.exit(0)
    # Find last config header
    segment = 0
    best = None
    for line in lines:
        if line.get('type') == 'config':
            segment = line.get('segment', 0)
            best = None
        elif line.get('status') == 'keep':
            metric = line.get('metric')
            if best is None or (line.get('type') != 'config' and metric is not None):
                if best is None or metric < best:
                    best = metric
    print(f'{best}' if best is not None else 'N/A')
except Exception as e:
    print('N/A')
" 2>/dev/null || echo "N/A"
}

# Get current git branch
state_current_branch() {
    git branch --show-current 2>/dev/null || echo ""
}

# Save orchestrator state
state_save() {
    local issue="$1"
    local phase="$2"
    local branch="$3"
    local status="$4"
    local file="${PROJECT_ROOT}/.agent/state.json"
    
    python3 -c "
import json, os, sys
from datetime import datetime
state = {}
if os.path.exists('$file'):
    try:
        with open('$file') as f:
            state = json.load(f)
    except:
        state = {}
state['issue_$issue'] = {
    'phase': '$phase',
    'branch': '$branch',
    'status': '$status',
    'updated_at': datetime.now().isoformat()
}
with open('$file', 'w') as f:
    json.dump(state, f, indent=2)
" 2>/dev/null || true
}

# Load orchestrator state
state_load() {
    local issue="$1"
    local file="${PROJECT_ROOT}/.agent/state.json"
    
    if [[ ! -f "$file" ]]; then
        echo "{}"
        return
    fi
    
    python3 -c "
import json, sys
try:
    with open('$file') as f:
        state = json.load(f)
    print(json.dumps(state.get('issue_$issue', {})))
except Exception as e:
    print('{}')
" 2>/dev/null || echo "{}"
}
