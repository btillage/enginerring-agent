"""Phase 02: Specify - Create spec.md from issue."""

from pathlib import Path

import structlog

from agentic_sdlc.lib.tracker import IssueTracker

logger = structlog.get_logger()


class SpecifyPhase:
    """Generates specification from issue details."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute specification phase."""
        logger.info("phase_specify_start", issue=issue)

        branch_name = branch or f"issue-{issue}"
        spec_dir = project_root / ".specify" / "specs" / branch_name
        spec_file = spec_dir / "spec.md"

        if spec_file.exists():
            logger.info("spec_exists", issue=issue)
            return

        # Fetch issue body from tracker
        tracker = IssueTracker()
        issue_data = tracker.get_issue(issue)
        title = issue_data.get("title", f"Issue #{issue}")
        body = issue_data.get("body", "")

        spec_content = f"""# Spec: {title}

## Source
GitHub Issue #{issue}

## Description
{body}

## Acceptance Criteria
- [ ] Feature is implemented according to description
- [ ] Tests cover all acceptance paths
- [ ] No regressions in existing functionality
- [ ] Documentation updated (if applicable)

## Notes
Auto-generated from issue #{issue}. Run /speckit.specify to refine.
"""

        spec_dir.mkdir(parents=True, exist_ok=True)
        spec_file.write_text(spec_content)
        logger.info("spec_created", issue=issue, path=str(spec_file))
