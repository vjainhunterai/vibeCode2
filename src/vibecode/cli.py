"""CLI entry point for vibecode."""

from __future__ import annotations

import argparse
import sys

from vibecode import __version__
from vibecode.config import get_settings
from vibecode.utils.logging import setup_logging


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vibecode",
        description="VibeCode agent development framework",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Main entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    settings = get_settings()
    log_level = "DEBUG" if args.debug else settings.log_level
    setup_logging(level=log_level)

    print(f"vibecode v{__version__} - ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())
