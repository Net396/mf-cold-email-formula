"""Entry: the cold-email subject line formula.

One reusable fill-in formula plus one filled example, in
fewer than 40 words total, written to entry.txt. Specific
leak, specific number, tiny ask: a busy stranger can judge
it in two seconds.
"""
import os

# Revised: formula and example mirror each other, under 40 words.
TEXT = (
    "Formula: [Name], your [specific leak] is costing "
    "[number] — worth a 2-line fix? "
    "Example: Maya, your checkout leak is costing 400 "
    "orders — worth a 2-line fix?"
)


def check_line(line):
    # Formula and example must mirror each other, so a
    # stranger sees the slots and the payoff at once.
    assert "[Name]" in line
    assert "Maya," in line
    assert line.count("2-line fix?") == 2
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT.split()) < 40, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
