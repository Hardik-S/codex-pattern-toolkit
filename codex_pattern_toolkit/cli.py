from __future__ import annotations

import argparse
import sys

from codex_pattern_toolkit.patterns import get_pattern, list_patterns
from codex_pattern_toolkit.renderers import render_index, render_runbook, render_skill


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="codex-pattern-toolkit",
        description="Render reusable Codex workflow patterns as lists, runbooks, or skill drafts.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List available workflow pattern slugs.")

    runbook = subparsers.add_parser("runbook", help="Render one pattern as a Markdown runbook.")
    runbook.add_argument("slug", help="Pattern slug to render.")

    skill = subparsers.add_parser("skill", help="Render one pattern as a Codex SKILL.md draft.")
    skill.add_argument("slug", help="Pattern slug to render.")

    subparsers.add_parser("index", help="Render a Markdown index of all patterns.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "list":
            for pattern in list_patterns():
                print(pattern.slug)
            return 0
        if args.command == "runbook":
            print(render_runbook(get_pattern(args.slug)), end="")
            return 0
        if args.command == "skill":
            print(render_skill(get_pattern(args.slug)), end="")
            return 0
        if args.command == "index":
            print(render_index(), end="")
            return 0
    except KeyError as error:
        print(str(error), file=sys.stderr)
        return 2

    parser.error(f"Unhandled command: {args.command}")
    return 2
