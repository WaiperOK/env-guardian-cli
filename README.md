# env-required-check

Validate that required environment variables are set based on a .env.example file.

## Install (dev)

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Usage

```bash
env-required-check --help
```

## Tests

```bash
python -m unittest discover -s tests
```
