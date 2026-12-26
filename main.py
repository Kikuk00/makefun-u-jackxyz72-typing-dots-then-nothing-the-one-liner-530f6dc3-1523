"""Emit a single short joke about a reply that almost happened.

The scene: three little dots bounce for a while, the person watching
tries very hard to look unbothered, and then the bubble quietly
vanishes with no message behind it. One small, lived-in habit carries
the personal detail, and the closing image treats the vanished reply
like a film that never got past its preview.
"""

from pathlib import Path

# The whole entry lives in one constant so it can be eyeballed at a
# glance against the contest cap before anything is written out.
CAP = 140
LINE = (
    "I laid my phone face-down like a grown-up, flipped it 11 times "
    "anyway, and the typing dots still ghosted me mid-trailer."
)


def check_line(text):
    """Refuse anything blank, multi-line, or over the character cap."""
    assert text.strip(), "the line must say something"
    assert text == text.strip(), "no stray padding at either end"
    assert "  " not in text, "single spaces keep the punch tidy"
    assert "\n" not in text, "the entry is one line only"
    assert len(text) <= CAP, f"{len(text)} chars exceeds the {CAP} cap"
    return text


def deliver(text, destination="/output/entry.txt"):
    """Write the line plus a trailing newline, making folders as needed."""
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main():
    ready = check_line(LINE)
    deliver(ready)
    print(ready)


if __name__ == "__main__":
    main()
