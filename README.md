# Codex Pattern Toolkit

Reusable skills and code extracted from successful Codex automation runs.

## Purpose

This repository captures the patterns that worked well across the Legacy Repo
Rebuilder, Portfolio Product Orchestrator, Portfolio Product Worker, and
Portfolio Product Fixer runs from May 11, 2026. The goal is to turn those
observed successes into reusable, reviewable assets instead of leaving them as
one-off run memory.

## Design Principles

- Keep workflows owner-scoped and publish only to `Hardik-S` unless a request
  explicitly names another owner.
- Preserve unrelated dirty work through exact staging, clean worktrees, or short
  verification directories.
- Prefer deterministic fixture-first products until server-side behavior,
  persistence, or secret handling is truly part of the product signal.
- Treat verification evidence as part of the shipped artifact: tests, build,
  smoke checks, production URL, commit SHA, and blocker state belong in the
  handoff.
- Convert repeated friction into a reusable command, template, or skill rule.

## Repository Layout

```text
codex_pattern_toolkit/
  cli.py          # stdlib CLI for listing and rendering patterns
  models.py       # typed WorkflowPattern contract
  patterns.py     # extracted workflow registry
  renderers.py    # Markdown runbook and SKILL.md renderers
skills/
  */SKILL.md      # reviewable Codex skill drafts generated from the registry
tests/
  test_*.py       # unittest coverage for registry and CLI behavior
docs/
  pattern-extraction.md
```

## Usage

List the extracted patterns:

```powershell
python -m codex_pattern_toolkit list
```

Render a runbook:

```powershell
python -m codex_pattern_toolkit runbook portfolio-worker
```

Render a Codex skill draft:

```powershell
python -m codex_pattern_toolkit skill quality-lag-fixer
```

Run verification:

```powershell
python -m unittest discover -s tests -v
```

## Extracted Patterns

- `legacy-modern-surface`: safe `modern/` rebuilds for older repos.
- `portfolio-orchestrator`: researched queue refresh and stack selection.
- `portfolio-worker`: one queued product shipped with tests, Vercel, and logs.
- `quality-lag-fixer`: delayed hardening pass after four newer worker turns.

## Promotion Path

The files under `skills/` are draft skill folders. They are intentionally kept in
this repo instead of being installed directly into `C:\Users\hshre\.codex\skills`
so they can be reviewed first. To promote one later, copy or install that skill
folder through the normal Codex skill workflow, then keep this repo as the source
of truth for future edits.
