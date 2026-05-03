"""Phase 03: Plan - Create plan.md from spec."""

from pathlib import Path

import structlog

logger = structlog.get_logger()


class PlanPhase:
    """Generates implementation plan from specification."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute planning phase."""
        logger.info("phase_plan_start", issue=issue)

        branch_name = branch or f"issue-{issue}"
        spec_dir = project_root / ".specify" / "specs" / branch_name
        plan_file = spec_dir / "plan.md"

        if plan_file.exists():
            logger.info("plan_exists", issue=issue)
            return

        plan_content = """# Implementation Plan

## Tech Stack
- Python 3.12+ with asyncio
- httpx for HTTP, websockets for WebSocket
- pydantic for data validation
- pytest + pytest-asyncio for testing

## Architecture
<!-- Describe modules, data flow, interfaces -->

## Data Model
<!-- Key entities and relationships -->

## API Contracts
<!-- Internal and external interfaces -->

## Testing Strategy
- Unit tests for business logic
- Integration tests for API clients

## Implementation Order
<!-- Numbered list of components to build -->

## Risks & Mitigations
<!-- What could go wrong and how to handle it -->

---
Auto-generated. Run /speckit.plan to refine.
"""

        spec_dir.mkdir(parents=True, exist_ok=True)
        plan_file.write_text(plan_content)
        logger.info("plan_created", issue=issue)
