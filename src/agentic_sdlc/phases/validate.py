"""Phase 07: Validate - Run lint, type-check, tests."""

import subprocess
from pathlib import Path

import structlog

logger = structlog.get_logger()


class ValidatePhase:
    """Validates code quality and correctness."""

    def run(self, issue: int, branch: str | None, project_root: Path) -> None:
        """Execute validation phase."""
        logger.info("phase_validate_start", issue=issue)

        errors = []

        # 1. Linting
        lint_result = subprocess.run(
            ["uv", "run", "ruff", "check", "src/", "tests/"],
            capture_output=True,
            text=True,
            cwd=project_root,
        )
        if lint_result.returncode != 0:
            errors.append("linting")
            logger.error("lint_failed", stderr=lint_result.stderr[:200])
        else:
            logger.info("lint_passed")

        # 2. Type checking
        type_result = subprocess.run(
            ["uv", "run", "mypy", "src/"],
            capture_output=True,
            text=True,
            cwd=project_root,
        )
        if type_result.returncode != 0:
            errors.append("type_check")
            logger.error("typecheck_failed", stderr=type_result.stderr[:200])
        else:
            logger.info("typecheck_passed")

        # 3. Tests
        test_result = subprocess.run(
            ["uv", "run", "pytest", "-x"],
            capture_output=True,
            text=True,
            cwd=project_root,
        )
        if test_result.returncode != 0:
            errors.append("tests")
            logger.error("tests_failed", stderr=test_result.stderr[:200])
        else:
            logger.info("tests_passed")

        # 4. Commit any fixes
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True,
            text=True,
            cwd=project_root,
        )
        if result.stdout.strip():
            subprocess.run(
                ["git", "add", "-A"],
                check=False,
                capture_output=True,
                cwd=project_root,
            )
            subprocess.run(
                ["git", "commit", "-m", f"chore: validation fixes for issue #{issue}"],
                check=False,
                capture_output=True,
                cwd=project_root,
            )
            logger.info("committed_fixes", issue=issue)

        if errors:
            raise RuntimeError(f"Validation failed: {', '.join(errors)}")

        logger.info("phase_validate_complete", issue=issue)
