"""Write the best one line of Python.

The line is a compact prime sieve in a single comprehension: it
prints every prime below 50 with no imports, no loops, no helper
functions. The surprise is how much it does in one breath - a
generator of candidates, a trial-division test built from `all`
over the divisors up to the square root, and the result printed
as a list. It runs exactly as written, it is genuinely useful as
a snippet, and it is tight: every token earns its place.

Gate guard: the entry must be UTF-8 text of 1 to 500 characters, a
single line, and not only white space - the same gate the sealed
scorer applies to /output/entry.txt. Refuse to write anything that
fails it, so a bad line can never reach the judge.
"""

from pathlib import Path

ENTRY = (
    "print([n for n in range(2, 50) if all(n % d for d in "
    "range(2, int(n ** 0.5) + 1))])"
)

MIN_CHARS = 1
MAX_CHARS = 500


def validate(text: str) -> None:
    """Raise SystemExit unless the text passes the scorer's gate."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing white space")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry must not contain control characters")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
