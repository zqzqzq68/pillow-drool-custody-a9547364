"""A midnight text from the pillow that has seen too much."""

import os

# The joke needs three beats: a texting opener, one grossly specific
# pillow-only detail, and a resigned final twist. Drool custody gives
# the pillow a grievance no blanket, mattress, or alarm clock could claim.
MESSAGE = (
    "u up? Your drool just filed for custody of my left corner, "
    "and after eight years, I am signing the papers in my sleep."
)


def checked_message() -> str:
    """Return the line only if it obeys the one-line gate."""
    text = MESSAGE.strip()
    if not text:
        raise ValueError("the pillow said nothing")
    if "\n" in text:
        raise ValueError("the pillow sent more than one line")
    if len(text) > 140:
        raise ValueError("the pillow rambled past 140 characters")
    if not text.endswith("."):
        raise ValueError("the pillow forgot its closing period")
    return text


def main() -> None:
    """Write the pillow's text where the grader expects it."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(checked_message())


if __name__ == "__main__":
    main()
