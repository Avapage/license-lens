"""Usage: license-lens <path to repo or LICENSE file> [--json]"""
from __future__ import annotations

import argparse
import json
import os

from . import __version__
from .core import identify_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="license-lens", description=__doc__)
    parser.add_argument("path", nargs="?", default=os.getcwd())
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)
    found, verdict = identify_path(args.path)
    if verdict is None:
        print(f"No LICENSE file found in {args.path}")
        return 1
    if args.json:
        print(json.dumps({"file": found, "spdx": verdict.spdx, "summary": verdict.summary}, indent=2))
    else:
        print(f"{found}: {verdict.spdx}")
        print(verdict.summary)
    return 0 if verdict.spdx != "UNKNOWN" else 1


if __name__ == "__main__":
    raise SystemExit(main())
