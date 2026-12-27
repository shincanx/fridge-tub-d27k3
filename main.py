#!/usr/bin/env python3
"""
The Fridge Will Not Testify

Angle notes for this one-liner, kept deliberately specific:
- The fridge is cast as a reluctant witness, not a narrator.
- A mystery tub is funnier than named leftovers because nobody
  in the household can honestly claim to know its biography.
- The joke stacks two small acts of negligence first: nothing
  gets a label, and nothing gets a date written on the lid.
- Only after that setup does the sniff test arrive, which is
  really an interrogation performed with one cautious nostril.
- The owner is not asking the fridge for information so much
  as demanding a confession from a cold, humming appliance.
- Testify is the load-bearing word: it turns a kitchen habit
  into a courtroom scene with no evidence and no counsel.
- The tub stays anonymous on purpose; naming soup, sauce, or
  rice would shrink the mystery and soften the accusation.
- Voice choice: dry, put-upon, slightly legalistic, because a
  fridge that has watched this ritual weekly would be tired.
- Rhythm choice: label nothing, date nothing, then the sniff,
  so the final clause lands like a verdict being refused.
- Nothing here blames the food; the comedy is the expectation
  that an appliance should solve a mystery its owner created.
- One line only, no tag, no explanation after the punch word.
- Revision pass: kept the tub unnamed and the owner unnamed,
  because the fridge's silence is the whole character here.
"""

import os
from pathlib import Path

# The exact entry text; the mystery tub remains unidentified,
# which is precisely why the fridge refuses to testify about it.
ENTRY = "You label nothing, date nothing, and then sniff a mystery tub like I'm supposed to testify."


def main() -> None:
    # Graders provide MAKEFUN_OUTPUT_DIR; local runs may not,
    # so fall back to /output exactly as the brief requires.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write the single line with no trailing decoration.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
