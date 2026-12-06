#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

Writes the single chosen line to ENTRY_OUT (or /output/entry.txt).
Pure stdlib, deterministic, no network, no subprocess.
"""
import os

LINE = (
    "After 1,642 snoozes in six years, I hand in my notice: my last alarm is "
    "Friday, and the church bells cover from Monday, they ring at seven, they "
    "ring for everyone, and they do not snooze."
)


def main():
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read-back verification: guard against a partial or truncated write.
    with open(out, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != LINE + "\n":
        raise SystemExit("entry.txt verification failed: content mismatch")


if __name__ == "__main__":
    main()
