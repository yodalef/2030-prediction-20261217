"""A single gentle forecast for household life a few years from now."""

import os
import sys

# The whole entry lives here: one warm, slightly sheepish glimpse of 2030.
PREDICTION = (
    "By 2030 we will apologise to the fridge for opening it at midnight, "
    "and it will quietly reply that the leftover cake was already "
    "counted against tomorrow."
)

CHAR_CAP = 160

# The joke leans on manners, not gadgets: by 2030 the appliances
# keep score, and we have started saying sorry to them first.


def emit(text):
    """Check the line against the cap, then drop it where the judge looks."""
    if not 1 <= len(text) <= CHAR_CAP:
        raise ValueError(f"prediction runs {len(text)} chars; cap is {CHAR_CAP}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


if __name__ == "__main__":
    written = emit(PREDICTION)
    print(f"wrote {len(PREDICTION)} characters to {written}")
    sys.exit(0)
