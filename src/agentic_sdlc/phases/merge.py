"""Phase 08: Merge - Push branch and create PR."""

import subprocess
from pathlib import Path

import structlog

from agentic_sdlc.lib.tracker import IssueTracker

logger = structlog.get_logger()


class MergePhase:
    """Handles merge and PR creation."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute merge phase."""
        logger.info("phase_merge_start", issue=issue)

        branch_name = branch or f"issue-{issue}"

        # Push branch
        push_result = subprocess.run(
            ["git", "push", "-u", "origin", branch_name],
            capture_output=True,
            text=True,
            cwd=project_root,
        )
        if push_result.returncode != 0:
            logger.warning("push_failed", stderr=push_result.stderr[:200])
            return

        # Create PR
        tracker = IssueTracker()
        issue_data = tracker.get_issue(issue)
        title = issue_data.get("title", f"feat: Issue #{issue}")

        body = f"""## Summary

Implements #{issue}

### Validation
- [x] Tests pass
- [x] Lint passes
- [x] Type checks pass

Closes #{issue}
"""

        pr_result = subprocess.run(
            ["gh", "pr", "create", "--title", title, "--body", body, "--base", "main"],
            capture_output=True,
            text=True,
            cwd=project_root,
        )

        if pr_result.returncode == 0:
            pr_url = pr_result.stdout.strip()
            tracker.comment_issue(issue, f"📋 **PR Created**: {pr_url}")
            logger.info("pr_created", issue=issue, url=pr_url)
        else:
            logger.warning("pr_creation_failed", stderr=pr_result.stderr[:200])

        logger.info("phase_merge_complete", issue=issue)
