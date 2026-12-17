"""Write the cat's one-line resignation letter to entry.txt."""

import os

ENTRY = (
    "Effective tonight, I resign after 11 years: you failed probation "
    "three times, and the closed bathroom door was your final warning."
)


def main() -> None:
    # Gate self-check: 1-200 characters, at most 25 words, one line.
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 200, f"character gate failed: {len(ENTRY)}"
    assert 1 <= len(words) <= 25, f"word gate failed: {len(words)}"
    assert "\n" not in ENTRY, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
