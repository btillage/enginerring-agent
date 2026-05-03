"""Phase 05: Implement - Execute tasks with TDD."""

import subprocess
from pathlib import Path

import structlog

logger = structlog.get_logger()


class ImplementPhase:
    """Executes implementation using test-driven development."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute implementation phase."""
        logger.info("phase_implement_start", issue=issue)

        branch_name = branch or f"issue-{issue}"
        spec_dir = project_root / ".specify" / "specs" / branch_name
        tasks_file = spec_dir / "tasks.md"

        if not tasks_file.exists():
            raise RuntimeError("tasks.md not found. Run task phase first.")

        # Check task completion
        tasks_content = tasks_file.read_text()
        total = tasks_content.count("- [")
        done = tasks_content.count("- [x]")

        logger.info("task_progress", issue=issue, done=done, total=total)

        if done == total and total > 0:
            logger.info("implementation_complete", issue=issue)
            return

        # Run tests to check current state
        result = subprocess.run(
            ["uv", "run", "pytest", "-x"],
            capture_output=True,
            cwd=project_root,
        )

        if result.returncode == 0:
            logger.info("tests_passing", issue=issue)
        else:
            logger.warning("tests_failing", issue=issue, stderr=result.stderr.decode()[:200])

        # Implementation is incomplete - needs agent to run /tdd
        raise RuntimeError(
            f"Implementation incomplete. Tasks: {done}/{total}. Run /tdd to continue."
        )
