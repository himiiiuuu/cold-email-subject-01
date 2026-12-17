"""Cold-email subject line formula entry.

Writes one reusable fill-in formula plus one filled example
(under 40 words total) to /output/entry.txt.
"""

import os

# Slots: recipient name, a named competitor, that competitor's concrete
# recent move, the measurable result it gained, and the recipient's own
# company. The example fills every slot with a specific, checkable detail
# (3 clicks, doubled trials) so a busy stranger sees relevance at a glance.
ENTRY = (
    "Formula: [Name], [competitor] just [specific move] and gained "
    "[result] — want [their company]'s answer?\n"
    "Example: Maya, Loopwork just cut onboarding to 3 clicks and "
    "doubled trials — want Northbeam's answer?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
