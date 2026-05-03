"""Phase 01: Align - Ensure constitution and CONTEXT.md exist."""

from pathlib import Path

import structlog

logger = structlog.get_logger()


class AlignPhase:
    """Ensures project alignment before specification."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute alignment phase."""
        logger.info("phase_align_start", issue=issue)

        constitution = project_root / ".specify" / "memory" / "constitution.md"
        if not constitution.exists():
            raise RuntimeError("Constitution missing. Run /speckit.constitution first.")

        context = project_root / "CONTEXT.md"
        if not context.exists():
            logger.warning("context_missing", issue=issue)
            context.write_text("# Domain Language\n\n<!-- Add domain terms here -->\n")

        # Create feature branch
        new_branch = branch or f"issue-{issue}"
        subprocess = __import__("subprocess")
        subprocess.run(["git", "checkout", "-b", new_branch], check=False, capture_output=True)

        logger.info("phase_align_complete", issue=issue, branch=new_branch)
