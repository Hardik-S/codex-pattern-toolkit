# Pattern Extraction Notes

## Evidence Window

These reusable assets were extracted from local automation evidence for the
12-hour window ending around 2026-05-11 12:45 America/Toronto. The source
signals were the successful behavior of:

- Legacy Repo Rebuilder
- Portfolio Product Orchestrator
- Portfolio Product Worker
- Portfolio Product Fixer

## What Worked Well

### Verification-first handoffs

The strongest runs did not stop at "files changed." They recorded exact commit
SHAs, commands, smoke checks, Vercel URLs, and blocker states. This made later
agents able to continue safely without re-discovering what had happened.

Reusable rule: every workflow pattern in `codex_pattern_toolkit.patterns`
contains `verification` and `handoff` fields. Rendered runbooks and skill drafts
surface those fields directly.

### Static fixture-first products

The portfolio worker runs were most reliable when they used deterministic
fixture data, Vite, React, TypeScript, Vitest, and static Vercel deploys. This
kept the demos public, cheap to verify, and free of API-key or personal-data
risk while still showing product judgment.

Reusable rule: `portfolio-worker` defaults to fixture-first static products and
defers Next.js, live AI, persistence, or Supabase until those capabilities are
part of the product signal.

### Delayed quality passes

The fixer was valuable because it trailed the worker by four completed turns.
That delay created enough evidence for critique while avoiding interference
with active builds. The best passes improved reviewer controls, artifact
generation, verification scripts, docs, headers, and deployment evidence.

Reusable rule: `quality-lag-fixer` encodes the four-turn gate as a precondition
and requires a fresh fixer worktree plus branch before edits.

### Clean isolation under concurrency

The successful runs did not force their way through dirty or concurrently
advanced coordination repos. They used exact staging, isolated worktrees,
rebases that preserved other logs, or short verification directories when long
Windows paths and `node_modules` cleanup failed.

Reusable rule: every pattern includes canonical blocker states and the two
equivalent failures stop rule.

### Legacy modernization without destructive refactors

Legacy Repo Rebuilder worked because it created focused `modern/` surfaces
instead of rewriting old projects wholesale. That gave old repos a current,
reviewable product face while preserving the original code.

Reusable rule: `legacy-modern-surface` requires a dedicated branch/worktree,
records source repo proof, and keeps changes under `modern/` unless the project
itself demands more.

## Code vs Skill Split

The toolkit keeps durable process data in Python because the same facts can be
rendered as a list, runbook, or `SKILL.md` draft. The skill folders are checked
in as human-reviewable artifacts because skill wording benefits from explicit
review before being installed globally.

## Rejected Alternatives

- Installing skills directly into global Codex skills during this pass: rejected
  because these are new drafts and should be reviewed before affecting future
  sessions.
- Creating one giant "automation success" skill: rejected because the four
  workflows have different triggers and failure modes.
- Encoding only prose documentation: rejected because reusable code gives a
  single registry that can render consistent future runbooks and skill drafts.
