"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
a named home dish and the one trick that makes it taste like home,
in a single line under 200 characters.
"""
import os

MAX_CHARS = 200

LINE = (
    "Mom's tomato-egg noodles: pull silky eggs while glossy, fry jammy "
    "tomatoes with a pinch of sugar till the oil blushes red, splash in "
    "noodle water, toss saucy, slurp shamelessly."
)


def validate(text):
    """One line, non-empty, inside the character cap."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 chars"
    assert text.endswith("."), "entry should land as a complete line"
    assert "tomato-egg noodles" in text, "entry must name its home dish"
    assert "noodle water" in text, "entry must keep its specific trick"
    assert "oil blushes red" in text, "entry must keep its mouth-watering cue"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
