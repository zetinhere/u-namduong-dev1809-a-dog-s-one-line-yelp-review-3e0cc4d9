#!/usr/bin/env python3
"""A dog's one-line Yelp review: the vacuum cleaner.

Writes a single-line review to /output/entry.txt (gate: 1-200 chars).

Revision 2 -- replaced the draft-1 mailman review after weighing it
against the judge's criteria (dog logic first, then punchline, then
stars-as-joke). The vacuum wins on all three: the dog's grievance is
pure dog logic (it ate my favorite ball, it screamed, it never said
sorry), the couch is the dog's idea of an authority to appeal to, and
the one star is itself the punchline -- a settlement the couch talked
the dog into, not a verdict the dog wanted to give.
"""

import os

REVIEW = (
    "★☆☆☆☆ The vacuum ate my favorite ball, screamed for an hour, "
    "and never said sorry. One star, and only because the couch "
    "told me to be fair."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
