# AGENTS.md

Rules for any agent working in this repo. Humans follow them too. This is the single rules file.

## Commands

| Task | Command |
|---|---|
| Install dependencies and git hooks | `make sync hooks` |
| Everything CI runs | `make check` |
| Fast loop | `make test` |

Run `make check` before you call work done. If it fails, the work is not done.

## Definition of done

1. A failing test existed before the code.
2. Every new or changed span or attribute has a test asserting its fields.
3. `make check` passes.
4. The PR description has What, Why, Verify, and Rollback filled in.

## Tests

- Never weaken a test to make it pass.
- A skip or a lint suppression needs a reason and an issue number.

## Claims

Verify a claim before stating it. Mark anything unverified as unverified. This project exists because a reviewer guessed.

## Decisions and dependencies

- Decisions are recorded as ADRs in `docs/adr/`.
- A spike ends in a short document in `docs/spikes/` with a recommendation. Decisions that follow become ADRs.
- Standard library first. A new dependency needs an ADR.
- No package named `util`, `common`, `helpers`, or `models`.

## Safety

- Every benchmark run has a spend cap. No run starts without one.
- Review agents execute code from the PR under test. They run in a sandbox with no network and no credentials in the environment.
- Never commit API keys or the private task set.

## Pull requests

- Use stacked PRs. One reason to change per PR.
- Aim for under 400 changed lines and about ten files, not counting tests and generated code. Group changes that share one reason to change. One PR per tiny item is too atomic.
- Refactors and renames get their own PR.
- PR description: What, Why, Verify, and Rollback, in 200 words at most.

## Writing

- Commit subject: `<area>: <lowercase imperative summary>`. 72 characters at most, no trailing period. Example: `scoring: keep a finding only when its test fails`.
- Docs: one job per file. Say it once. No em dashes.

## Debt

Do not fix debt inside a feature PR. File an issue labeled `debt` and mark the spot with `TODO(#123)`.

## Gates

These files judge the work, so a PR that changes them waits for the owner: `.github/`, `.githooks/`, `scripts/`, `AGENTS.md`, `Makefile`, `ruff.toml`, `ty.toml`, and the `[tool.pytest.ini_options]` table in `pyproject.toml`.

Do not add a `CLAUDE.md`: Claude Code would read it in place of this file.
