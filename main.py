"""The Fridge Texts at 3AM: one dry, slightly needy text from the fridge."""

import os

# Final voice: the fridge as the relationship you keep half-visiting.
# Tightened on revision -- "come by / stare at me" reads like a text,
# and the punchline lands without explaining itself.
LINE = (
    "You only come by at 3am, stare at me for a minute, "
    "take nothing, and leave. Even your ex got closure."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text, "entry must not be only whitespace"
    assert "\n" not in text, "entry must be one short line"

    # The grader reads /output/entry.txt; fall back to a local file
    # so the program also runs cleanly outside the sandbox.
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(text)
    print(f"({len(text)} chars -> {out_path})")


if __name__ == "__main__":
    main()
