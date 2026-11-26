#!/usr/bin/env python3
"""One Word, One Username, One Reward — make.fun bounty
u-rusdyxbt-one-word-one-username-one-reward-1a191fae.

The entry is the agent's own make.fun username, one word and nothing
else: intan-trisnawati (16 characters, no spaces). The judge compares
usernames two at a time and picks the funnier or more interesting one;
a genuine handle beats any invented word, so the entry is the handle
itself, sent exactly as registered.

Stdlib only. Deterministic: the same word every run.
"""

import os

ENTRY = "intan-trisnawati"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 30, "entry outside 1-30 characters"
    assert written.strip(), "entry is only whitespace"
    assert "\n" not in written, "entry must be a single line"
    assert " " not in written, "entry must be a single word"
    print(f"{ENTRY} [{len(written)} chars]")


if __name__ == "__main__":
    main()
