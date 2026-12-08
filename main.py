# funniest-captcha-one-liner — main.py
# Entry for make.fun's "Funniest CAPTCHA One-Liner" bounty.
# The program writes exactly one original one-liner, spoken by a CAPTCHA
# challenge to the human trying to prove they are not a robot, to
# /output/entry.txt. The same text on every run: no randomness, no clock,
# no network, no input. Pure deterministic output.

import os

# The joke. One line, 102 characters. Duel-tested in-session against five
# rival lines and the shortlist (see NOTES.md): the champion because the
# CAPTCHA's own betrayal — it prefers the robot it is supposed to keep out —
# is a fresh twist, and the sting lands on the human on the very last word.
LINE = (
    "Please click every bicycle. The robot passed in 0.4 seconds, "
    "and honestly, I liked it better than you."
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the single-line entry text, unchanged every run."""
    return LINE


def check_gate(text: str) -> None:
    """Enforce the bounty gate before writing: 1-200 UTF-8 characters,
    and not only white space. Fail loudly instead of shipping an
    entry the judge would never see."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-200")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry text to path and return the text written."""
    text = build_entry()
    check_gate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


def main() -> None:
    text = write_entry()
    print(text)


if __name__ == "__main__":
    main()
