"""The Comment Above the Code — make.fun entry.

Writes one line, exactly as a developer would leave it above fragile
production code, to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The line confesses a live, specific failure every codebase has: a function
was copied, nobody knows which copy actually runs, and nobody dares delete
either one. Two beats ("Yes ... No ..."), punchline on the last words.
"""

import os

ENTRY = "// Yes, this is a copy of the function above. No, I do not know which one runs."


def main() -> None:
    """Write ENTRY to entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
