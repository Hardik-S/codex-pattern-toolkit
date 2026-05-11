from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WorkflowPattern:
    """A reusable automation pattern with enough structure to render docs or skills."""

    slug: str
    title: str
    trigger: str
    goal: str
    preconditions: tuple[str, ...]
    steps: tuple[str, ...]
    verification: tuple[str, ...]
    handoff: tuple[str, ...]
    rules: tuple[str, ...]
    blocker_states: tuple[str, ...]
    next_actions: tuple[str, ...]
