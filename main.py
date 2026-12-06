"""One Line to Your Past Self Before That Trade (variant 4).

Writes exactly one message to /output/entry.txt: a warning to the
entrant's past self, moments before one specific trade. This variant
is the listing-pump chase: market-buying a freshly listed token at
the top, watching it dump, then watching it moon without you.
Pure stdlib, deterministic, no network.
"""

# The moment the line is aimed at: 9:04 a.m., the listing just went live.
OPENING = (
    "You, 9:04 a.m., market-buying 2,000 WIF at $4.12 "
    "with your last $600 the second it lists,"
)

# The crowd's voice, quoted: the hype that made the top look like a floor.
CROWD = (
    "the group chat screaming \"this is the one\" "
    "while the chart is already vertical,"
)

# The irreversible turn: dump, then the moon that happens without you.
TURN = "it dumps to $3.31 by lunch, then moons to $5.80 without you, and you watch it go."

# The landing line: short, and it names the mistake outright.
LANDING = "You bought the top."


def build_line() -> str:
    """Join the named parts into the single output text."""
    return "\n".join([OPENING, CROWD, TURN, LANDING])


def gate(text: str) -> bool:
    """Check the text fits the one-line gate before writing it.

    A valid entry is UTF-8 text of 1 to 280 characters, not only
    whitespace, with no leading or trailing blank space.
    """
    if not text or not text.strip():
        return False
    if text != text.strip():
        return False
    if not 1 <= len(text) <= 280:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main() -> None:
    """Write the entry text to /output/entry.txt."""
    import os

    text = build_line()
    if not gate(text):
        raise SystemExit(f"entry failed the gate at {len(text)} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
