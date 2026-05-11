---
name: quality-lag-fixer
description: Use when a shipped portfolio product has enough newer worker turns to justify a focused hardening pass.
---

# Quality Lag Fixer

## Objective

Improve the oldest eligible product through UI, correctness, tests, docs, verification, and deploy evidence without interfering with active workers.

## Preconditions

- The target is the oldest unfixed worker turn with at least four newer completed worker turns after it.
- A fresh fixer branch and worktree exist.
- Active worker/fixer worktrees are not edited, deleted, force-pushed, or rewritten.

## Workflow

1. Run read-only critique across product value, code architecture, verification risk, and documentation handoff.
2. Pick a non-duplicative hardening slice that addresses real review risk.
3. Add or update tests before product changes when behavior changes.
4. Verify from a clean or short path if Windows long paths or `node_modules` cleanup fail.
5. Update Vercel deployment evidence, then log fixer and run-log commits in the coordination repo.

## Verification

- `npm run verify` or equivalent test/typecheck/build bundle
- `git diff --check`
- Source-only redaction scan for public demos
- Local HTTP smoke or built-output smoke
- Vercel production smoke
- GitHub Actions verify when configured

## Handoff

- Target task and repo
- Fresh worktree and fixer branch
- Final project commit SHA
- What changed and why it was non-duplicative
- Verification evidence and deploy URL
- Known audit caveats
- Next eligible fixer target

## Guardrails

- Do not touch a product until four newer completed worker turns exist.
- Keep concurrent work by rebasing and narrowing the patch rather than overwriting it.
- Leave PR-only hardening as a PR when `main` has advanced with overlapping fixes.
- After two equivalent failures on one surface, switch surfaces, isolate, or stop `blocked-cleanly`.

## Blocker Handling

Use canonical blocker states only: `auth-ok`, `auth-invalid`, `config-inaccessible`, `transport-blocked`, `acl-denied`, `dirty-worktree`, `dirty-worktree-entangled`.

If a GitHub, package, deploy, transport, ACL, or dirty-worktree surface fails twice in an equivalent way, stop retrying that surface. Switch surfaces, isolate in a clean worktree or staging directory, or report `blocked-cleanly` with Target, Account, Org/team/project, Remote, Public/private/ACL state, Preflight result, Dirty paths, Attempts used, and Next safe action.
