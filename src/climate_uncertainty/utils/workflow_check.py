"""Workflow check utilities for Step 00.

This module validates that the project root ``workflow.md`` exists and contains
the current design terms required by the workflow-aware seminar setup.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REQUIRED_DESIGN_CHECKS: tuple[tuple[str, tuple[str, ...]], ...] = (
	("dataset", ("MMLEAv2",)),
	("variable", ("tas",)),
	("scenario", ("SSP370",)),
	(
		"baseline period",
		("1995-2014", "1995--2014", "1995–2014", r"1995\text{--}2014"),
	),
	(
		"near-term period",
		("2021-2040", "2021--2040", "2021–2040", r"2021\text{--}2040"),
	),
	(
		"mid-term period",
		("2041-2060", "2041--2060", "2041–2060", r"2041\text{--}2060"),
	),
	(
		"long-term period",
		("2081-2100", "2081--2100", "2081–2100", r"2081\text{--}2100"),
	),
	("region NEU", ("NEU",)),
	("region WCE", ("WCE",)),
	("region MED", ("MED",)),
	("model ACCESS-ESM1-5", ("ACCESS-ESM1-5",)),
	("model CanESM5", ("CanESM5",)),
	("model CESM2(CMIP6)", ("CESM2(CMIP6)",)),
	("model E3SMv2", ("E3SMv2",)),
	("model MPI-ESM1-2-LR", ("MPI-ESM1-2-LR",)),
	("total members", ("166 members", "Total members | 166", "N=166", "N = 166", "=166")),
	("SNR", ("SNR",)),
	(
		"threshold exceedance probability",
		("threshold exceedance probability", "threshold exceedance probabilities"),
	),
	("hierarchical bootstrap", ("hierarchical bootstrap", "Hierarchical bootstrap")),
	(
		"balanced 20-member sensitivity",
		("balanced 20-member sensitivity", "balanced 20-member sensitivity analysis"),
	),
)


@dataclass(frozen=True)
class WorkflowCheckResult:
    """Result object for workflow validation."""

    missing_file: bool
    missing_items: tuple[str, ...]

    @property
    def ok(self) -> bool:
        """Return True only when all required checks are present."""
        return not self.missing_file and not self.missing_items


def _normalize(text: str) -> str:
    normalized = text.casefold()
    normalized = normalized.replace("\r\n", "\n")
    normalized = normalized.replace(r"\text{--}", "-")
    normalized = normalized.replace("--", "-")
    normalized = normalized.replace("–", "-")
    normalized = normalized.replace("—", "-")
    return normalized


def check_workflow_design(root: Path) -> WorkflowCheckResult:
    """Validate workflow.md exists and includes the current required design."""
    workflow_path = root / "workflow.md"
    if not workflow_path.exists():
        return WorkflowCheckResult(missing_file=True, missing_items=())

    raw_text = workflow_path.read_text(encoding="utf-8", errors="replace")
    normalized_text = _normalize(raw_text)

    missing: list[str] = []
    for label, variants in REQUIRED_DESIGN_CHECKS:
        if not any(_normalize(variant) in normalized_text for variant in variants):
            missing.append(label)

    return WorkflowCheckResult(missing_file=False, missing_items=tuple(missing))


def format_report(result: WorkflowCheckResult) -> str:
    """Create a human-readable report for CLI use."""
    if result.ok:
        return "Step 00 workflow check passed. workflow.md exists and contains required current-design terms."

    lines: list[str] = ["Step 00 workflow check failed."]
    if result.missing_file:
        lines.append("- Missing file: workflow.md")
    for item in result.missing_items:
        lines.append(f"- Missing required content: {item}")
    return "\n".join(lines)
