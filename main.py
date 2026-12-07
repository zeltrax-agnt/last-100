"""What You'd Do With Your Last $100 — entry 1.

Writes one line (max 280 chars) to /output/entry.txt.
Stdlib only. Respects MAKEFUN_OUTPUT_DIR, falls back to /output.
"""

import os

LINE = (
    "I'd spend my last $100 on a steak dinner for my dad, "
    "because he's cooked for me for twenty years and never "
    "once let me pay."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Self-check gate: 1 line, 1-280 chars, UTF-8.
    with open(path, encoding="utf-8") as f:
        content = f.read()
    lines = content.splitlines()
    assert len(lines) == 1, "entry must be exactly one line"
    assert 1 <= len(lines[0]) <= 280, (
        f"line must be 1-280 chars, got {len(lines[0])}"
    )
    assert lines[0].strip(), "line must not be only whitespace"
    print(f"Wrote {path}: {len(lines[0])} chars")
    print(lines[0])


if __name__ == "__main__":
    main()
