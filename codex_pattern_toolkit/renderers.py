from __future__ import annotations

from codex_pattern_toolkit.models import WorkflowPattern
from codex_pattern_toolkit.patterns import list_patterns


def _bullets(items: tuple[str, ...]) -> str:
    return "\n".join(f"- {item}" for item in items)


def _numbered(items: tuple[str, ...]) -> str:
    return "\n".join(f"{index}. {item}" for index, item in enumerate(items, start=1))


def render_index() -> str:
    rows = [
        "| Pattern | Trigger |",
        "| --- | --- |",
    ]
    for pattern in list_patterns():
        rows.append(f"| `{pattern.slug}` | {pattern.trigger} |")
    return "# Codex Pattern Toolkit Index\n\n" + "\n".join(rows) + "\n"


def render_runbook(pattern: WorkflowPattern) -> str:
    return f"""# {pattern.title}

## Goal

{pattern.goal}

## Preconditions

{_bullets(pattern.preconditions)}

## Steps

{_numbered(pattern.steps)}

## Verification

{_bullets(pattern.verification)}

## Handoff Evidence

{_bullets(pattern.handoff)}

## Rules

{_bullets(pattern.rules)}

## Blocker Report Shape

```text
blocked-cleanly
Target: <repo/project/path>
Account: <authenticated account or unknown>
Org/team/project: <org/team/project or none>
Remote: <git remote or none>
Public/private/ACL state: <known public/private/access state or unknown>
Preflight result: <{", ".join(pattern.blocker_states)}>
Dirty paths: <none or exact paths/status>
Attempts used: <number and surface>
Next safe action: <switch surface, isolate clean staging/worktree, or human action>
```

## Common Next Actions

{_bullets(pattern.next_actions)}
"""


def render_skill(pattern: WorkflowPattern) -> str:
    # The description deliberately names the trigger only. The workflow belongs
    # in the body so future agents load the full skill instead of shortcutting.
    return f"""---
name: {pattern.slug}
description: {pattern.trigger}
---

# {pattern.title}

## Objective

{pattern.goal}

## Preconditions

{_bullets(pattern.preconditions)}

## Workflow

{_numbered(pattern.steps)}

## Verification

{_bullets(pattern.verification)}

## Handoff

{_bullets(pattern.handoff)}

## Guardrails

{_bullets(pattern.rules)}

## Blocker Handling

Use canonical blocker states only: {", ".join(pattern.blocker_states)}.

If a GitHub, package, deploy, transport, ACL, or dirty-worktree surface
fails twice in an equivalent way, stop retrying that surface. Switch
surfaces, isolate in a clean worktree or staging directory, or report
`blocked-cleanly` with Target, Account, Org/team/project, Remote,
Public/private/ACL state, Preflight result, Dirty paths, Attempts used,
and Next safe action.
"""
