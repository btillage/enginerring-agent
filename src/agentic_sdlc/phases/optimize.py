"""Phase 06: Optimize - Run autoresearch on performance-critical modules."""

from pathlib import Path

import structlog

from agentic_sdlc.lib.tracker import IssueTracker

logger = structlog.get_logger()


class OptimizePhase:
    """Optimizes performance of implemented code."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute optimization phase."""
        logger.info("phase_optimize_start", issue=issue)

        # Check if issue mentions performance
        tracker = IssueTracker()
        issue_data = tracker.get_issue(issue)
        body = issue_data.get("body", "").lower()

        perf_words = ["performance", "optimize", "speed", "latency", "benchmark"]
        if not any(word in body for word in perf_words):
            logger.info("optimization_skipped", issue=issue, reason="no_perf_keywords")
            return

        # Check if autoresearch is available
        autoresearch_skill = (
            Path.home() / ".config" / "opencode" / "skills" / "autoresearch" / "SKILL.md"
        )
        if not autoresearch_skill.exists():
            logger.warning("autoresearch_not_installed", issue=issue)
            return

        logger.info("optimization_ready", issue=issue)
        # In full implementation, this would trigger the autoresearch loop
        # For now, we mark it as ready for the agent to run /autoresearch
