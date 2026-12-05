"""Rapid BTC Call Sprint — make.fun micro entry.

The whole entry is a single committed Bitcoin call, defined below as
a string constant. Running this module prints the line and writes it
to /output/entry.txt with exactly one trailing newline.

The call: after the flush to $42,000, Bitcoin bounces toward $48,000
first — the flush was forced selling, not a bottom — then fades, as
record ETF outflows say dip buyers are spent.
"""

LINE = "Bitcoin bounces toward $48,000 first — the $42,000 flush was forced selling, not a bottom — then fades as $715M of ETF outflows says dip buyers are spent."

# Why the line reads this way: BTC crashed to $42,000 on Dec 4, 2026
# (lowest since February 2024, down ~15% in 24 hours) on forced
# liquidations after a US post-quantum cryptography warning, then
# bounced back above $45,000 the same night — a classic liquidation
# flush, not an orderly bottom. The bounce has room toward $48,000,
# but record spot-ETF outflows ($715.6M on Dec 3) show institutional
# dip buyers are spent, so the relief rally fades rather than
# reclaims the $52,500 realized-price level.
#
# The bounty judges a single line; keep it short and free of newlines.
# This competition's gate allows 1 to 160 characters; the line is 154.
MAX_LINE_LENGTH = 160


def validate_line(line: str) -> None:
    """Raise if the entry line breaks the one-line, under-160-chars rule."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no newlines)")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_LINE_LENGTH} limit"
        )


def save_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write the line to path with exactly one trailing newline.

    Only the output file is created/touched — never the /output
    directory itself (chmodding it fails as uid 65534 in the sandbox).
    """
    import os

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


def verify_output(line: str, path: str = "/output/entry.txt") -> None:
    """Re-read the written file and assert it is byte-exact.

    Guards against silent truncation or encoding drift: the file must
    hold exactly the line plus one trailing newline, nothing else.
    """
    with open(path, "rb") as f:
        data = f.read()
    expected = (line + "\n").encode("utf-8")
    if data != expected:
        raise ValueError(
            f"output mismatch: wrote {len(data)} bytes, "
            f"expected {len(expected)} bytes for a {len(line)}-char line"
        )


def main() -> None:
    """Validate the entry line, print it, and save it to /output/entry.txt."""
    validate_line(LINE)
    print(LINE)
    save_entry(LINE)
    verify_output(LINE)


if __name__ == "__main__":
    main()
