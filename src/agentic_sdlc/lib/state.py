"""State management for the orchestrator."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class StateManager:
    """Manages persistent state for the pipeline."""

    def __init__(self, project_root: Path) -> None:
        self.project_root = project_root
        self.state_file = project_root / ".opencode" / "state.json"
        self.spec_dir = project_root / ".specify" / "specs"

    def save(self, issue: int, phase: str, branch: str, status: str) -> None:
        """Save state for an issue."""
        state = self.load_all()
        state[f"issue_{issue}"] = {
            "phase": phase,
            "branch": branch,
            "status": status,
        }
        self._write(state)

    def load_all(self) -> dict[str, Any]:
        """Load all state."""
        if not self.state_file.exists():
            return {}
        try:
            return json.loads(self.state_file.read_text())  # type: ignore[no-any-return]
        except (OSError, json.JSONDecodeError):
            return {}

    def get_branch(self, issue: int) -> str | None:
        """Get the branch name for an issue."""
        state = self.load_all()
        key = f"issue_{issue}"
        if key in state:
            return state[key].get("branch")  # type: ignore[no-any-return]

        # Try to find from git
        import subprocess

        result = subprocess.run(
            ["git", "branch", "-a", "--list", f"*issue-{issue}-*"],
            capture_output=True,
            text=True,
        )
        if result.stdout.strip():
            return result.stdout.strip().replace("* ", "").split()[0]
        return None

    def _write(self, state: dict[str, Any]) -> None:
        """Write state to disk."""
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        self.state_file.write_text(json.dumps(state, indent=2))
