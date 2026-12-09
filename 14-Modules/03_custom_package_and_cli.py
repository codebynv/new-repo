"""Testable argparse CLI module with subcommands and structured exit codes.

Level: Advanced
Author: Nirav Vala

Sample CLI Invocations:
    python 03_custom_package_and_cli.py sum 10 20 30 -> 60.0
    python 03_custom_package_and_cli.py slug "Python CLI Tool" -> python-cli-tool
"""

import argparse
import re
from typing import Optional


def build_parser() -> argparse.ArgumentParser:
    """Construct the CLI argument parser with `sum` and `slug` subcommands."""
    parser = argparse.ArgumentParser(
        prog="pytool",
        description="Modular Python CLI demonstration tool.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    sum_parser = subparsers.add_parser("sum", help="Sum numeric arguments")
    sum_parser.add_argument("numbers", nargs="+", type=float, help="Numbers to add")

    slug_parser = subparsers.add_parser("slug", help="Convert text to URL slug")
    slug_parser.add_argument("text", help="Input string to slugify")

    return parser


def run_cli(argv: Optional[list[str]] = None) -> tuple[int, str]:
    """Parse argv and execute the selected subcommand, returning (code, output)."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "sum":
        return 0, str(sum(args.numbers))
    if args.command == "slug":
        slug = re.sub(r"[^a-z0-9]+", "-", args.text.lower()).strip("-")
        return 0, slug

    return 1, "Unknown command"


def main() -> None:
    """Verify CLI subcommands programmatically and print sample output."""
    code1, out1 = run_cli(["sum", "10", "20", "30.5"])
    code2, out2 = run_cli(["slug", "Python Learning & Practice!"])

    assert code1 == 0 and out1 == "60.5"
    assert code2 == 0 and out2 == "python-learning-practice"

    print("CLI `sum 10 20 30.5` ->", out1)
    print("CLI `slug 'Python Learning & Practice!'` ->", out2)


if __name__ == "__main__":
    main()
