"""Failover and recovery strategies for phase failures."""

from __future__ import annotations

import subprocess
from pathlib import Path

import structlog

logger = structlog.get_logger()


class FailoverHandler:
    """Handles recovery when a phase fails."""

    def handle(self, phase: str, issue: int, branch: str | None) -> bool:
        """Attempt to recover from a phase failure."""
        logger.info("attempting_failover", phase=phase, issue=issue)

        match phase:
            case "01-align":
                return self._handle_align()
            case "02-specify":
                return self._handle_specify(issue)
            case "05-implement":
                return self._handle_implement()
            case "06-optimize":
                return self._handle_optimize()
            case "07-validate":
                return self._handle_validate()
            case _:
                logger.warning("no_failover_strategy", phase=phase)
                return False

    def _handle_align(self) -> bool:
        """Skip alignment if docs already exist."""
        cwd = Path.cwd()
        has_context = (cwd / "CONTEXT.md").exists()
        has_constitution = (cwd / ".specify" / "memory" / "constitution.md").exists()
        if has_context and has_constitution:
            logger.info("failover_align_skipped")
            return True
        return False

    def _handle_specify(self, issue: int) -> bool:
        """Use issue body as raw spec."""
        from agentic_sdlc.lib.tracker import IssueTracker

        tracker = IssueTracker()
        issue_data = tracker.get_issue(issue)
        body = issue_data.get("body", "")

        if body and len(body) > 100:
            branch = f"issue-{issue}"
            spec_dir = Path.cwd() / ".specify" / "specs" / branch
            spec_dir.mkdir(parents=True, exist_ok=True)
            (spec_dir / "spec.md").write_text(body)
            logger.info("failover_specify_from_issue_body")
            return True
        return False

    def _handle_implement(self) -> bool:
        """Check if tests actually pass."""
        result = subprocess.run(
            ["uv", "run", "pytest", "-x"],
            capture_output=True,
        )
        if result.returncode == 0:
            logger.info("failover_implement_tests_pass")
            return True
        return False

    def _handle_optimize(self) -> bool:
        """Optimization failures are non-blocking."""
        logger.info("failover_optimize_skipped")
        return True

    def _handle_validate(self) -> bool:
        """Try auto-fixing common issues."""
        subprocess.run(
            ["uv", "run", "ruff", "check", "--fix", "src/", "tests/"],
            capture_output=True,
        )
        subprocess.run(
            ["uv", "run", "ruff", "format", "src/", "tests/"],
            capture_output=True,
        )

        result = subprocess.run(["uv", "run", "pytest", "-x"], capture_output=True)
        if result.returncode == 0:
            logger.info("failover_validate_auto_fixed")
            return True
        return False
