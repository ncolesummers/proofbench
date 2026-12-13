"""Check a commit message against the writing rules in AGENTS.md."""

import re
import sys
from pathlib import Path

MAX_SUBJECT = 72
EM_DASH = chr(0x2014)
EXEMPT = ("Merge ", "Revert ", "fixup! ", "squash! ", "amend! ")
AREA = r"[a-z0-9][a-z0-9/_.-]*"
SUBJECT = re.compile(rf"{AREA}(, {AREA})*: [a-z0-9]")


def check(message: str) -> str | None:
    """Return what is wrong with the message, or None when it follows the rules."""
    lines = [line for line in message.splitlines() if not line.startswith("#")]
    subject = lines[0] if lines else ""
    if subject.startswith(EXEMPT):
        return None
    if not subject:
        return "empty subject"
    if len(subject) > MAX_SUBJECT:
        return f"subject is {len(subject)} characters"
    if not SUBJECT.match(subject):
        return "subject does not match the format"
    if subject.endswith("."):
        return "subject ends with a period"
    if len(lines) > 1 and lines[1].strip():
        return "the second line must be blank"
    if EM_DASH in "\n".join(lines):
        return "message contains an em dash"
    return None


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: check_commit_msg.py <commit-msg-file>", file=sys.stderr)
        return 2
    message = Path(argv[1]).read_text(encoding="utf-8")
    problem = check(message)
    if problem is None:
        return 0
    subject = message.splitlines()[0] if message else ""
    print(f"commit message: {problem}", file=sys.stderr)
    print(f"  got:  {subject}", file=sys.stderr)
    print(
        f"  want: <area>: <lowercase imperative summary>, {MAX_SUBJECT} characters"
        " at most, no trailing period",
        file=sys.stderr,
    )
    print("  e.g.  scoring: keep a finding only when its test fails", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
