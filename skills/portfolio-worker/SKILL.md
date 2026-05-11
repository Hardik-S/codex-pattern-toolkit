---
name: portfolio-worker
description: Use when one queued portfolio product should be built, verified, deployed, and logged.
---

# Portfolio Worker

## Objective

Ship exactly one coherent product slice from the queue with public repo, tests, build, deployment, and handoff evidence.

## Preconditions

- Queue has an unblocked task selected from the latest `origin/main` snapshot.
- Product repo will be under `Hardik-S` and public unless sensitive data requires private visibility.
- A dedicated product worktree exists under `automation-runs/worktrees`.

## Workflow

1. Create the GitHub repo and seed `main` before feature work.
2. Build a fixture-first Vite React TypeScript app with typed data and README decision notes.
3. Add deterministic tests for scoring, classification, or artifact generation.
4. Deploy static output to Vercel and verify the production alias.
5. Mark the queue task done only after product and coordination commits are pushed.

## Verification

- `npm ci`
- `npm run test -- --run`
- `npm run build`
- Built-output smoke for product title and key artifact text
- Vercel production smoke

## Handoff

- Product repo, branch, main commit SHA
- Production URL and deploy id when available
- Verification command results
- Queue/log coordination commit SHA
- Tooling caveats and next safe task

## Guardrails

- Build one product slice; do not consume multiple queue tasks in one worker run.
- If local preview fails twice, switch to built-output smoke before claiming no progress.
- If package cleanup fails in a long automation path, switch to a short clean verification directory.
- After two equivalent failures on one surface, switch surfaces, isolate, or stop `blocked-cleanly`.

## Blocker Handling

Use canonical blocker states only: `auth-ok`, `auth-invalid`, `config-inaccessible`, `transport-blocked`, `acl-denied`, `dirty-worktree`, `dirty-worktree-entangled`.

If a GitHub, package, deploy, transport, ACL, or dirty-worktree surface fails twice in an equivalent way, stop retrying that surface. Switch surfaces, isolate in a clean worktree or staging directory, or report `blocked-cleanly` with Target, Account, Org/team/project, Remote, Public/private/ACL state, Preflight result, Dirty paths, Attempts used, and Next safe action.
