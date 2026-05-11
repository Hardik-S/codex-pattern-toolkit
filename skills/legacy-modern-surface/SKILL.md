---
name: legacy-modern-surface
description: Use when an older Hardik-S repository needs a safe modern/ surface without disturbing its original app.
---

# Legacy Modern Surface

## Objective

Create a documented static `modern/` rebuild that proves current product judgment while preserving legacy code.

## Preconditions

- Target repository is owned by `Hardik-S`.
- Default branch SHA and repository age are recorded before editing.
- A dedicated branch and worktree exist for the rebuild.

## Workflow

1. Select one eligible legacy repo and record selection evidence.
2. Create or continue a `modern/` path with `index.html`, `styles.css`, `app.js`, and `README.md`.
3. Keep the surface static unless the legacy project already requires a build system.
4. Document what the modern surface changes, what it preserves, and what should happen next.

## Verification

- `node --check modern/app.js`
- `git diff --check`
- Local HTTP smoke for `modern/index.html` when feasible
- Vercel production smoke when deployed

## Handoff

- Repository, branch, worktree, commit SHA
- Files changed under `modern/`
- Verification commands and exact smoke result
- Deploy URL when available
- Next safe action

## Guardrails

- Do not rewrite unrelated legacy application files to force progress.
- If a `modern/` path already exists, continue it instead of creating a competing surface.
- After two equivalent failures on one surface, switch to a safe verification or deploy surface.

## Blocker Handling

Use canonical blocker states only: `auth-ok`, `auth-invalid`, `transport-blocked`, `no-remote`, `dirty-worktree`, `dirty-worktree-entangled`.

If a GitHub, package, deploy, transport, ACL, or dirty-worktree surface fails twice in an equivalent way, stop retrying that surface. Switch surfaces, isolate in a clean worktree or staging directory, or report `blocked-cleanly` with Target, Account, Org/team/project, Remote, Public/private/ACL state, Preflight result, Dirty paths, Attempts used, and Next safe action.
