"""Issue tracker integration via GitHub CLI."""

from __future__ import annotations

import subprocess
from typing import Any

import structlog

logger = structlog.get_logger()


class IssueTracker:
    """Wraps GitHub CLI for issue operations."""

    def _gh(self, *args: str) -> subprocess.CompletedProcess[str]:
        """Run a gh command."""
        return subprocess.run(
            ["gh", *args],
            capture_output=True,
            text=True,
        )

    def list_ready_issues(self) -> list[int]:
        """List all open issues labeled ready-for-agent."""
        result = self._gh(
            "issue",
            "list",
            "--state",
            "open",
            "--label",
            "ready-for-agent",
            "--json",
            "number",
            "--jq",
            ".[].number",
        )
        if result.returncode != 0:
            logger.warning("failed_to_list_issues", error=result.stderr)
            return []

        numbers = [int(n.strip()) for n in result.stdout.strip().split("\n") if n.strip()]
        logger.info("found_ready_issues", count=len(numbers))
        return numbers

    def get_issue(self, number: int) -> dict[str, Any]:
        """Get issue details."""
        result = self._gh(
            "issue",
            "view",
            str(number),
            "--json",
            "number,title,body,labels,state",
        )
        if result.returncode != 0:
            return {}
        import json

        return json.loads(result.stdout)  # type: ignore[no-any-return]

    def label_issue(self, number: int, label: str) -> None:
        """Set the primary label on an issue."""
        # Remove old status labels
        self._gh(
            "issue",
            "edit",
            str(number),
            "--remove-label",
            "needs-triage,needs-info,ready-for-agent,ready-for-human,in-progress,done,failed",
        )
        # Add new label
        self._gh("issue", "edit", str(number), "--add-label", label)
        logger.info("labeled_issue", issue=number, label=label)

    def comment_issue(self, number: int, body: str) -> None:
        """Add a comment to an issue."""
        self._gh("issue", "comment", str(number), "--body", body)
        logger.info("commented_issue", issue=number)

    def create_issue(self, title: str, body: str, labels: str = "needs-triage") -> int | None:
        """Create a new issue."""
        result = self._gh(
            "issue",
            "create",
            "--title",
            title,
            "--body",
            body,
            "--label",
            labels,
        )
        if result.returncode == 0:
            # Parse issue number from URL
            url = result.stdout.strip()
            try:
                return int(url.split("/")[-1])
            except (ValueError, IndexError):
                pass
        return None
