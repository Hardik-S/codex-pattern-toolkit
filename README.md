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

The initial bootstrap exists so subsequent reusable code and skill drafts can be
committed and pushed incrementally.
