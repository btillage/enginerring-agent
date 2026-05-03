"""Core orchestration engine for the agentic SDLC pipeline."""

from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import structlog

from agentic_sdlc.lib.failover import FailoverHandler
from agentic_sdlc.lib.state import StateManager
from agentic_sdlc.lib.tracker import IssueTracker
from agentic_sdlc.phases.align import AlignPhase
from agentic_sdlc.phases.implement import ImplementPhase
from agentic_sdlc.phases.merge import MergePhase
from agentic_sdlc.phases.optimize import OptimizePhase
from agentic_sdlc.phases.plan import PlanPhase
from agentic_sdlc.phases.specify import SpecifyPhase
from agentic_sdlc.phases.task import TaskPhase
from agentic_sdlc.phases.validate import ValidatePhase

logger = structlog.get_logger()


@dataclass
class OrchestratorConfig:
    """Configuration for the orchestrator."""

    hitl_mode: bool = False
    skip_optimize: bool = False
    skip_validate: bool = False
    max_retries: int = 3


class Orchestrator:
    """Manages the full agentic SDLC pipeline."""

    def __init__(self, config: OrchestratorConfig | None = None) -> None:
        self.config = config or OrchestratorConfig()
        self.project_root = Path.cwd()
        self.state = StateManager(self.project_root)
        self.tracker = IssueTracker()
        self.failover = FailoverHandler()

        self.phases = [
            ("01-align", AlignPhase()),
            ("02-specify", SpecifyPhase()),
            ("03-plan", PlanPhase()),
            ("04-task", TaskPhase()),
            ("05-implement", ImplementPhase()),
        ]

        if not self.config.skip_optimize:
            self.phases.append(("06-optimize", OptimizePhase()))

        if not self.config.skip_validate:
            self.phases.append(("07-validate", ValidatePhase()))

        self.phases.append(("08-merge", MergePhase()))

    def init_project(self, target: Path, name: str) -> None:
        """Initialize a new project with agentic-sdlc scaffolding."""
        target.mkdir(parents=True, exist_ok=True)

        # Create directories
        (target / "src" / name.replace("-", "_")).mkdir(parents=True)
        (target / "tests" / "unit").mkdir(parents=True)
        (target / "tests" / "integration").mkdir(parents=True)
        (target / "docs" / "adr").mkdir(parents=True)
        (target / ".opencode" / "command").mkdir(parents=True)
        (target / ".specify" / "memory").mkdir(parents=True)

        # Write template files
        from agentic_sdlc import templates

        templates.write_all(target, name)

        logger.info("project_initialized", target=str(target), name=name)

    def process_issue(self, issue_number: int) -> bool:
        """Process a single issue through the full pipeline."""
        logger.info("processing_issue", issue=issue_number)

        branch: str | None = None
        failed_phases: list[str] = []

        for phase_name, phase in self.phases:
            success = self._run_phase(phase_name, phase, issue_number, branch)
            if not success:
                failed_phases.append(phase_name)
                logger.error("phase_failed", phase=phase_name, issue=issue_number)
                break

            # Update branch after align phase
            if phase_name == "01-align":
                branch = self.state.get_branch(issue_number)

        if not failed_phases:
            logger.info("issue_complete", issue=issue_number)
            self.tracker.label_issue(issue_number, "done")
            return True
        else:
            logger.error("issue_failed", issue=issue_number, phase=failed_phases[-1])
            self.tracker.label_issue(issue_number, "failed")
            return False

    def process_all_ready(self) -> None:
        """Process all issues labeled ready-for-agent."""
        issues = self.tracker.list_ready_issues()
        if not issues:
            logger.info("no_ready_issues")
            return

        for issue in issues:
            self.process_issue(issue)

    def _run_phase(
        self,
        phase_name: str,
        phase: Any,
        issue: int,
        branch: str | None,
    ) -> bool:
        """Run a single phase with retries and failover."""
        logger.info("running_phase", phase=phase_name, issue=issue)

        for attempt in range(1, self.config.max_retries + 1):
            try:
                phase.run(issue, branch, self.project_root)
                self.state.save(issue, phase_name, branch or "", "complete")
                logger.info("phase_complete", phase=phase_name, attempt=attempt)
                return True
            except Exception as e:
                logger.warning(
                    "phase_attempt_failed",
                    phase=phase_name,
                    attempt=attempt,
                    error=str(e),
                )
                if attempt < self.config.max_retries:
                    backoff = 2**attempt
                    time.sleep(backoff)

        # All retries exhausted, try failover
        if self.failover.handle(phase_name, issue, branch):
            logger.info("failover_resolved", phase=phase_name)
            return True

        # Escalate
        self.tracker.label_issue(issue, "needs-info")
        self.tracker.comment_issue(
            issue,
            f"🚨 **Orchestrator Failure**\n"
            f"Phase: `{phase_name}`\n"
            f"Branch: `{branch}`\n"
            f"Error: Failed after {self.config.max_retries} attempts + failover.\n"
            f"Needs human investigation.",
        )
        return False

    def load_state(self) -> dict[str, Any]:
        """Load current pipeline state."""
        return self.state.load_all()
