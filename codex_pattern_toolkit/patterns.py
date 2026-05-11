from __future__ import annotations

from codex_pattern_toolkit.models import WorkflowPattern


# These patterns intentionally store process as structured data. That makes the
# lessons reusable by CLIs, generated skills, and future automation prompts
# without rewriting the same operational rules in multiple places.
_PATTERNS: tuple[WorkflowPattern, ...] = (
    WorkflowPattern(
        slug="legacy-modern-surface",
        title="Legacy Modern Surface",
        trigger="Use when an older Hardik-S repository needs a safe modern/ surface without disturbing its original app.",
        goal="Create a documented static modern/ rebuild that proves current product judgment while preserving legacy code.",
        preconditions=(
            "Target repository is owned by Hardik-S.",
            "Default branch SHA and repository age are recorded before editing.",
            "A dedicated branch and worktree exist for the rebuild.",
        ),
        steps=(
            "Select one eligible legacy repo and record selection evidence.",
            "Create or continue a modern/ path with index.html, styles.css, app.js, and README.md.",
            "Keep the surface static unless the legacy project already requires a build system.",
            "Document what the modern surface changes, what it preserves, and what should happen next.",
        ),
        verification=(
            "node --check modern/app.js",
            "git diff --check",
            "Local HTTP smoke for modern/index.html when feasible",
            "Vercel production smoke when deployed",
        ),
        handoff=(
            "Repository, branch, worktree, commit SHA",
            "Files changed under modern/",
            "Verification commands and exact smoke result",
            "Deploy URL when available",
            "Next safe action",
        ),
        rules=(
            "Do not rewrite unrelated legacy application files to force progress.",
            "If a modern/ path already exists, continue it instead of creating a competing surface.",
            "After two equivalent failures on one surface, switch to a safe verification or deploy surface.",
        ),
        blocker_states=(
            "auth-ok",
            "auth-invalid",
            "transport-blocked",
            "no-remote",
            "dirty-worktree",
            "dirty-worktree-entangled",
        ),
        next_actions=(
            "Add Vercel preview.",
            "Add mobile or accessibility smoke evidence.",
            "Extend modern/ with one focused user workflow.",
        ),
    ),
    WorkflowPattern(
        slug="portfolio-orchestrator",
        title="Portfolio Orchestrator",
        trigger="Use when a portfolio product queue needs fresh project ideas, stack selection, or queue repair before workers build.",
        goal="Refresh the worker queue with researched, differentiated, worker-ready project slices.",
        preconditions=(
            "Coordination repo is clean or an isolated worktree is available.",
            "README, orchestrator prompt, current queue, run log, daily plan, and automation memories have been read.",
            "Current market and hiring signals have been checked when the queue is being reshaped.",
        ),
        steps=(
            "Preserve completed tasks as evidence before replacing active queued items.",
            "Choose one default stack for the day and state rejected/deferred stacks.",
            "Generate ten worker-ready tasks with buyer, workflow, artifact, repo name, visibility, Vercel fit, and validation path.",
            "Refresh state/daily/YYYY-MM-DD.md, state/queue.md, and state/run-log.md.",
            "Commit and push coordination changes.",
        ),
        verification=(
            "git diff --check HEAD~1..HEAD",
            "git status --short --branch",
            "git ls-remote origin refs/heads/main",
            "Queue count check for active IDs",
        ),
        handoff=(
            "Selected stack and rejected alternatives",
            "First active queued task",
            "Completed tasks preserved",
            "Coordination commit SHA",
            "Preflight result and dirty paths",
        ),
        rules=(
            "Avoid repeating the same demo shape unless the buyer, risk, and artifact are materially different.",
            "Treat deterministic fixture-first Vite apps as default until live AI, persistence, or secret boundaries are essential.",
            "Do not overwrite worker log updates during rebase; preserve concurrent worker evidence.",
        ),
        blocker_states=(
            "auth-ok",
            "auth-invalid",
            "transport-blocked",
            "dirty-worktree",
            "dirty-worktree-entangled",
        ),
        next_actions=(
            "Run the portfolio worker on the first queued task.",
            "Run a read-only research refresh before the next major queue reshaping.",
        ),
    ),
    WorkflowPattern(
        slug="portfolio-worker",
        title="Portfolio Worker",
        trigger="Use when one queued portfolio product should be built, verified, deployed, and logged.",
        goal="Ship exactly one coherent product slice from the queue with public repo, tests, build, deployment, and handoff evidence.",
        preconditions=(
            "Queue has an unblocked task selected from the latest origin/main snapshot.",
            "Product repo will be under Hardik-S and public unless sensitive data requires private visibility.",
            "A dedicated product worktree exists under automation-runs/worktrees.",
        ),
        steps=(
            "Create the GitHub repo and seed main before feature work.",
            "Build a fixture-first Vite React TypeScript app with typed data and README decision notes.",
            "Add deterministic tests for scoring, classification, or artifact generation.",
            "Deploy static output to Vercel and verify the production alias.",
            "Mark the queue task done only after product and coordination commits are pushed.",
        ),
        verification=(
            "npm ci",
            "npm run test -- --run",
            "npm run build",
            "Built-output smoke for product title and key artifact text",
            "Vercel production smoke",
        ),
        handoff=(
            "Product repo, branch, main commit SHA",
            "Production URL and deploy id when available",
            "Verification command results",
            "Queue/log coordination commit SHA",
            "Tooling caveats and next safe task",
        ),
        rules=(
            "Build one product slice; do not consume multiple queue tasks in one worker run.",
            "If local preview fails twice, switch to built-output smoke before claiming no progress.",
            "If package cleanup fails in a long automation path, switch to a short clean verification directory.",
            "After two equivalent failures on one surface, switch surfaces, isolate, or stop blocked-cleanly.",
        ),
        blocker_states=(
            "auth-ok",
            "auth-invalid",
            "config-inaccessible",
            "transport-blocked",
            "acl-denied",
            "dirty-worktree",
            "dirty-worktree-entangled",
        ),
        next_actions=(
            "Run quality-lag-fixer once four newer worker turns exist.",
            "Queue the next worker task from the latest origin/main snapshot.",
        ),
    ),
    WorkflowPattern(
        slug="quality-lag-fixer",
        title="Quality Lag Fixer",
        trigger="Use when a shipped portfolio product has enough newer worker turns to justify a focused hardening pass.",
        goal="Improve the oldest eligible product through UI, correctness, tests, docs, verification, and deploy evidence without interfering with active workers.",
        preconditions=(
            "The target is the oldest unfixed worker turn with at least four newer completed worker turns after it.",
            "A fresh fixer branch and worktree exist.",
            "Active worker/fixer worktrees are not edited, deleted, force-pushed, or rewritten.",
        ),
        steps=(
            "Run read-only critique across product value, code architecture, verification risk, and documentation handoff.",
            "Pick a non-duplicative hardening slice that addresses real review risk.",
            "Add or update tests before product changes when behavior changes.",
            "Verify from a clean or short path if Windows long paths or node_modules cleanup fail.",
            "Update Vercel deployment evidence, then log fixer and run-log commits in coordination repo.",
        ),
        verification=(
            "npm run verify or equivalent test/typecheck/build bundle",
            "git diff --check",
            "Source-only redaction scan for public demos",
            "Local HTTP smoke or built-output smoke",
            "Vercel production smoke",
            "GitHub Actions verify when configured",
        ),
        handoff=(
            "Target task and repo",
            "Fresh worktree and fixer branch",
            "Final project commit SHA",
            "What changed and why it was non-duplicative",
            "Verification evidence and deploy URL",
            "Known audit caveats",
            "Next eligible fixer target",
        ),
        rules=(
            "Do not touch a product until four newer completed worker turns exist.",
            "Keep concurrent work by rebasing and narrowing the patch rather than overwriting it.",
            "Leave PR-only hardening as a PR when main has advanced with overlapping fixes.",
            "After two equivalent failures on one surface, switch surfaces, isolate, or stop blocked-cleanly.",
        ),
        blocker_states=(
            "auth-ok",
            "auth-invalid",
            "config-inaccessible",
            "transport-blocked",
            "acl-denied",
            "dirty-worktree",
            "dirty-worktree-entangled",
        ),
        next_actions=(
            "Advance to the next eligible target only after logs are pushed.",
            "Record persistent audit caveats instead of forcing breaking dependency downgrades.",
        ),
    ),
)


def list_patterns() -> tuple[WorkflowPattern, ...]:
    return _PATTERNS


def get_pattern(slug: str) -> WorkflowPattern:
    for pattern in _PATTERNS:
        if pattern.slug == slug:
            return pattern
    available = ", ".join(pattern.slug for pattern in _PATTERNS)
    raise KeyError(f"Unknown pattern {slug!r}. Available patterns: {available}")
