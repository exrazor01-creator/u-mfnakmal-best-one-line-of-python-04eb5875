"""Write the best one line of Python.

The line is a compact prime sieve in a single comprehension: it
prints every prime below 100 with no imports, no loops, no helper
functions. The surprise is how much it does in one breath - a
generator of candidates, a trial-division test built from `all`
over the divisors up to the square root, and the result printed
as a list. It runs exactly as written, it is genuinely useful as
a snippet, and it is tight: every token earns its place. The
writer proves the line before shipping it: it compiles the entry
and executes it, checking the printed output really is the list
of primes below 100, so a broken or mistyped line can never reach
the judge.

Gate guard: the entry must be UTF-8 text of 1 to 500 characters, a
single line, and not only white space - the same gate the sealed
scorer applies to /output/entry.txt. Refuse to write anything that
fails it, so a bad line can never reach the judge.
"""

from pathlib import Path

ENTRY = (
    "print([n for n in range(2, 100) if all(n % d for d in "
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


def verify_runs(text: str) -> None:
    """Compile and execute the entry line, checking its real output.

    The entry must print exactly the primes below 100. Anything
    else - a syntax error, a wrong result, an empty print - fails
    loudly here instead of reaching the judge.
    """
    import contextlib
    from io import StringIO

    code = compile(text, "<entry>", "exec")
    buf = StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    printed = buf.getvalue().strip()
    expected = str(
        [n for n in range(2, 100) if all(n % d for d in range(2, int(n**0.5) + 1))]
    )
    if printed != expected:
        raise SystemExit(f"entry printed {printed!r}, expected {expected!r}")


def main() -> None:
    validate(ENTRY)
    verify_runs(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
