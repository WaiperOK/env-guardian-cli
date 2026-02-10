from __future__ import annotations

import argparse
import json
import sys

from .core import missing_keys, parse_env_example


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="env-required-check")
    p.add_argument("--example", default=".env.example", help="Path to .env.example (default: .env.example)")
    p.add_argument("--json", action="store_true", help="Output JSON")
    ns = p.parse_args(argv)

    try:
        with open(ns.example, "r", encoding="utf-8") as f:
            required = parse_env_example(f.read())
    except FileNotFoundError:
        p.error(f"File not found: {ns.example}")

    missing = missing_keys(required)
    if ns.json:
        json.dump({"required": required, "missing": missing}, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        if missing:
            sys.stdout.write("Missing env vars:\n")
            for k in missing:
                sys.stdout.write(f"- {k}\n")
        else:
            sys.stdout.write("OK: all required env vars are set\n")

    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
