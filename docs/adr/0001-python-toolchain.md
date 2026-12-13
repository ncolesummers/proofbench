# 1. Python toolchain for the benchmark

Date: 2026-12-12. Status: accepted.

## Context

The benchmark is built on the Inspect framework, which is a Python library. The repository needs a toolchain before any research starts, and one command that runs every gate, locally and in CI.

This ADR covers the language the benchmark is written in. The language of the code under review is a separate question, left to the task design spike.

## Decision

- **Python 3.13**, pinned in `.python-version`. Inspect requires 3.11 or later. 3.13 is a conservative choice. It was not chosen by testing other versions.
- **uv** manages the environment and the lockfile. `uv.lock` is committed, and every gate runs with `--locked`.
- **inspect-ai** is the one runtime dependency.
- **ruff** lints and formats, configured in `ruff.toml`.
- **ty** checks types, configured in `ty.toml`.
- **pytest** runs the tests.
- **Git hooks** are tracked shell scripts in `.githooks/`, enabled by `make hooks`, which sets `core.hooksPath`. No hook manager is installed.
- **`make check`** runs everything CI runs. CI installs the locked dependencies with `make sync`, then calls `make check`.
- **CI** uses `actions/checkout` and `astral-sh/setup-uv`, both pinned by commit SHA.
- The commit subject rule is checked by `scripts/check_commit_msg.py`, standard library only.

## Consequences

- Lint and type configuration live outside `pyproject.toml`, so a dependency change does not touch a gate file. The pytest table is the exception and is listed as a gate in `AGENTS.md`.
- Hooks run only after `make hooks`. A fresh clone has none until then. CI is the gate that cannot be skipped.
- ty is younger than mypy and pyright. If it blocks work, replacing it takes a new ADR.
- OpenTelemetry, Weaver, and any agent framework are not part of this decision. Each arrives with its own ADR after its spike.
