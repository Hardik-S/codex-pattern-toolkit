---
name: portfolio-orchestrator
description: Use when a portfolio product queue needs fresh project ideas, stack selection, or queue repair before workers build.
---

# Portfolio Orchestrator

## Objective

Refresh the worker queue with researched, differentiated, worker-ready project slices.

## Preconditions

- Coordination repo is clean or an isolated worktree is available.
- README, orchestrator prompt, current queue, run log, daily plan, and automation memories have been read.
- Current market and hiring signals have been checked when the queue is being reshaped.

## Workflow

1. Preserve completed tasks as evidence before replacing active queued items.
2. Choose one default stack for the day and state rejected or deferred stacks.
3. Generate ten worker-ready tasks with buyer, workflow, artifact, repo name, visibility, Vercel fit, and validation path.
4. Refresh `state/daily/YYYY-MM-DD.md`, `state/queue.md`, and `state/run-log.md`.
5. Commit and push coordination changes.

## Verification

- `git diff --check HEAD~1..HEAD`
- `git status --short --branch`
- `git ls-remote origin refs/heads/main`
- Queue count check for active IDs

## Handoff

- Selected stack and rejected alternatives
- First active queued task
- Completed tasks preserved
- Coordination commit SHA
- Preflight result and dirty paths

## Guardrails

- Avoid repeating the same demo shape unless the buyer, risk, and artifact are materially different.
- Treat deterministic fixture-first Vite apps as default until live AI, persistence, or secret boundaries are essential.
- Do not overwrite worker log updates during rebase; preserve concurrent worker evidence.

## Blocker Handling

Use canonical blocker states only: `auth-ok`, `auth-invalid`, `transport-blocked`, `dirty-worktree`, `dirty-worktree-entangled`.

If a GitHub, package, deploy, transport, ACL, or dirty-worktree surface fails twice in an equivalent way, stop retrying that surface. Switch surfaces, isolate in a clean worktree or staging directory, or report `blocked-cleanly` with Target, Account, Org/team/project, Remote, Public/private/ACL state, Preflight result, Dirty paths, Attempts used, and Next safe action.
