#!/usr/bin/env python3
"""Entry for the make.fun bounty "Late Again: The One-Line Excuse Contest".

Writes the funniest one-line excuse for being late, 160 characters or
fewer, to /output/entry.txt. No stock traffic or alarm line: the gap
between what the calendar said and what the body heard becomes a labour
negotiation the speaker lost. Offline, deterministic, stdlib only.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry - my calendar said 'leave at 8,' my body heard 'think about "
    "leaving at 8,' and negotiations ran long."
)
MAX_CHARS = 160


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    assert line.startswith("Sorry"), "it must read as an excuse said out loud"
    for needle in ("calendar", "my body heard", "negotiations ran long"):
        assert needle in line, f"missing detail: {needle}"
    assert line.index("negotiations") > len(line) // 2, "punchline lands late"
    for stock in ("traffic", "alarm clock", "the bus"):
        assert stock not in line.lower(), f"stock excuse phrase: {stock}"


def main() -> int:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data, "read-back mismatch"
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {out}")
    print("sha256", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
