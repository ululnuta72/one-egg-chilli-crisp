"""One egg, upgraded by a single spoonful of chilli crisp.

The trick is the oil: the egg fries in it, the white is basted
with it, and the crisp bits land on top. Lacy edges, runny
yolk, heat and crunch from one addition and one pan.
"""

import os
from pathlib import Path

LINE = (
    "Crack one egg into sizzling chilli crisp and spoon the oil "
    "over the white until the edges lace and the yolk stays "
    "runny: crispy, fiery, three minutes."
)

MAX_CHARS = 179

# What the one addition has to deliver, in eating order:
# texture first, then the yolk, then the heat.
PROMISES = ("crispy", "runny", "fiery")


def promises_kept(text):
    """Name which breakfast promises the line manages to make."""
    lowered = text.lower()
    return tuple(word for word in PROMISES if word in lowered)


def validate(text):
    """Reject anything the gate would reject, before writing."""
    if not text or text != text.strip():
        raise ValueError("line must be non-empty and trimmed")
    if "\n" in text or "\r" in text:
        raise ValueError("line must fit on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, cap is {MAX_CHARS}")
    if "  " in text:
        raise ValueError("line must not contain double spaces")
    if "#" in text or "http" in text.lower():
        raise ValueError("line must carry no hashtags or links")
    if not text.isascii():
        raise ValueError("line should stay plain ASCII")
    if "egg" not in text.lower():
        raise ValueError("line must name the egg it upgrades")
    if len(promises_kept(text)) < len(PROMISES):
        raise ValueError("line must promise crispy, runny and fiery")
    return text


def output_path():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    text = validate(LINE)
    target = output_path()
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("written line differs from the original")
    kept = ", ".join(promises_kept(text))
    print(f"line saved to {target} ({len(text)} characters; {kept})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
