"""Phase 04: Task - Break plan into tasks."""

from pathlib import Path

import structlog

logger = structlog.get_logger()


class TaskPhase:
    """Breaks implementation plan into actionable tasks."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute task decomposition phase."""
        logger.info("phase_task_start", issue=issue)

        branch_name = branch or f"issue-{issue}"
        spec_dir = project_root / ".specify" / "specs" / branch_name
        tasks_file = spec_dir / "tasks.md"

        if tasks_file.exists():
            logger.info("tasks_exists", issue=issue)
            return

        tasks_content = """# Tasks

## Phase 1: Foundation
- [ ] Set up module structure
- [ ] Define pydantic models
- [ ] Write unit tests for models

## Phase 2: Implementation
- [ ] Implement core logic
- [ ] Implement API client
- [ ] Add error handling

## Phase 3: Integration
- [ ] Wire components together
- [ ] Integration tests
- [ ] Performance baseline

## Phase 4: Validation
- [ ] All tests pass
- [ ] Type checking passes
- [ ] Linting passes

---
Auto-generated. Run /to-issues or /speckit.tasks to refine.
"""

        spec_dir.mkdir(parents=True, exist_ok=True)
        tasks_file.write_text(tasks_content)
        logger.info("tasks_created", issue=issue)
