# env-guardian-cli

Environment contract validator for local and CI environments.

## Overview

Validate runtime environment completeness against a declared .env.example contract.

## Why This Exists

Run before startup to fail fast when required environment variables are missing.

## Features

- Parses .env.example with comment/export support
- Clear missing-variable diagnostics
- JSON output for CI gates and scripts
- Deterministic exit codes for pipeline control

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Quick Start

```bash
env-guardian-cli --example .env.example
env-guardian-cli --example .env.example --json
```

## Development

```bash
python -m pip install -U pip
python -m pip install -e . ruff build
ruff check src tests
PYTHONPATH=src python -m unittest discover -s tests
python -m build
```

## CI

This repository uses GitHub Actions for linting, test execution, and package build validation on every push and pull request.

## Security Notes

- Treat this repository as a developer utility, not a hosted auth platform.
- Review outputs before making security decisions in production environments.
