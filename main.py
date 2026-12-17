#!/usr/bin/env python3
"""Just One More Dependency entry: one 142-character line to /output/entry.txt."""
import os
import sys

TEXT = "Just one more: is-odd was archived, so I need is-even, its 14 transitive cousins, and a helper to tell node_modules this is still a to-do app."


def output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main():
    assert len(TEXT) == 142, len(TEXT)
    assert 1 <= len(TEXT) <= 200
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
