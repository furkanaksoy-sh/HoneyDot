#!/usr/bin/env python3
# SPDX-License-Identifier: MIT OR Apache-2.0
"""HoneyDot — Local dotfile honeypot & canary leak detector."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

__version__ = "0.1.0"


def build_parser() -> argparse.ArgumentParser:
    """Create and configure the root CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="honeydot",
        description=(
            "Local dotfile honeypot and canary token CLI for detecting "
            "unauthorized secret access and exfiltration."
        ),
    )
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point returning a POSIX exit status code."""
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
