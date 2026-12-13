"""Tests for the commit subject rule in AGENTS.md."""

import pytest
from check_commit_msg import check

EM_DASH = chr(0x2014)


@pytest.mark.parametrize(
    "message",
    [
        "repo: add toolchain and gates",
        "docs/adr: record the toolchain",
        "ci, make: run make check",
        "repo: add gates\n\nA body that explains why.",
        "repo: add gates\n\nCo-Authored-By: Someone <someone@example.com>",
        "repo: add gates\n# a git comment line\n",
        "x: " + "a" * 69,
        "Merge branch 'main' into feature",
        'Revert "repo: add gates"',
        "fixup! repo: add gates",
    ],
)
def test_accepts(message: str) -> None:
    assert check(message) is None


@pytest.mark.parametrize(
    ("message", "want"),
    [
        ("", "empty subject"),
        ("# only a comment\n", "empty subject"),
        ("x: " + "a" * 70, "subject is 73 characters"),
        ("add toolchain", "does not match"),
        ("Repo: add toolchain", "does not match"),
        ("repo: Add toolchain", "does not match"),
        ("repo:add toolchain", "does not match"),
        ("repo: add toolchain.", "ends with a period"),
        ("repo: add toolchain\nno blank line", "second line must be blank"),
        (f"repo: add toolchain {EM_DASH} and gates", "em dash"),
        (f"repo: add toolchain\n\nBody {EM_DASH} with a dash.", "em dash"),
    ],
)
def test_rejects(message: str, want: str) -> None:
    problem = check(message)
    assert problem is not None
    assert want in problem
