from __future__ import annotations

import os


def parse_env_example(text: str) -> list[str]:
    keys: list[str] = []
    for line in text.splitlines():
        raw = line.strip()
        if not raw or raw.startswith("#"):
            continue
        if raw.startswith("export "):
            raw = raw[len("export ") :].strip()
        if "=" in raw:
            key = raw.split("=", 1)[0].strip()
        else:
            key = raw.strip()
        if key and key not in keys:
            keys.append(key)
    return keys


def missing_keys(required: list[str], environ: dict[str, str] | None = None) -> list[str]:
    env = environ if environ is not None else os.environ
    return [k for k in required if not env.get(k)]
