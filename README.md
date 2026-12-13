# proofbench

A benchmark for AI code review, and a portable PR review skill that the benchmark measures.

## Status

Nothing is built yet. The repository holds the toolchain, the rules, and a backlog of research spikes. No task set, skill, or result exists.

## The question

How far can an automated reviewer be trusted on code written by junior developers? A reviewer that reads a diff and cannot run anything will guess, and each guess has to be checked by hand.

## The idea

The skill follows the find, prove, fix pattern described in the Claude cookbook's [PR review crew](https://platform.claude.com/cookbook/claude-agent-sdk-pr-review-crew-pr-review-crew). One agent lists doubts. A second writes a test per finding. Plain code, not a model, runs each test on the PR and on the base commit, and keeps a finding only if the results prove it. For a regression, that means the test fails on the PR and passes on base. The cookbook has separate rules for bugs in new code and for broken promises.

The benchmark will report how well that works: bugs found, false findings, cost, and time, per combination of skill, agent harness, and model.

## Planned parts

1. The PR review skill, with the proof rule in scripts shipped with it and structured findings written to a file.
2. A benchmark built on [Inspect](https://inspect.aisi.org.uk/).
3. An OpenTelemetry trace for every run that follows the GenAI semantic conventions, and a record of where each framework deviates from them.
4. A public website that presents the results.

What each part looks like is open. The [issues](https://github.com/ncolesummers/proofbench/issues) hold the research spikes that decide it.

## Working here

```
make sync hooks   # install dependencies and git hooks
make check        # everything CI runs
```

Rules are in [AGENTS.md](AGENTS.md). Decisions are in [docs/adr](docs/adr).
