"""Cold-email subject-line formula entry.

Writes one reusable fill-in formula plus one filled example to
/output/entry.txt (under the 40-word cap).
Mechanism: an aggregated review-mention receipt -- public reviews
already name the pain repeatedly, so the count is believable where
an invented internal metric would not be.
"""

import os

ENTRY = (
    "Formula: [Name], [n] of your last [N] reviews mention "
    "[pain]; [fix] inside. Example: Nora, 7 of your last 12 "
    "reviews mention slow replies; 2-line fix inside."
)


def main() -> None:
    # Guard the brief's caps before writing: under 40 words total,
    # and the formula/example pair stays in the 90-160 byte band.
    assert len(ENTRY.split()) < 40, "entry must stay under 40 words"
    assert 90 <= len(ENTRY.encode("utf-8")) <= 160, "byte band"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
