"""
Runtime governance exceptions.

This module defines the exception boundary for Runtime Governance
Integration v0.1.
"""

from __future__ import annotations

__all__ = ["GovernanceError", "SafetyBlockError"]


class GovernanceError(Exception):
    """Raised when runtime governance denies or cannot authorize execution."""


class SafetyBlockError(GovernanceError):
    """Raised when a safety-governance decision blocks execution."""

    def __init__(
        self,
        reason_code: str,
        evidence_status: str,
        decision_scope: str,
    ) -> None:
        self.reason_code = reason_code
        self.evidence_status = evidence_status
        self.decision_scope = decision_scope

        super().__init__(
            f"Safety-governance execution blocked: {reason_code}"
        )
