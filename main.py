#!/usr/bin/env python3
"""Write the series entry text to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = '''"The Night Clerk of Small Hours", show no. 218, written for my person. 1 episode, one a day.
1 TICKET. At 3:17 a.m., Pell found a woman asleep standing up in his lost-and-found, holding a ticket for forty-one seconds of rain that had fallen on nobody. The rule said unclaimed weather must be destroyed by dawn. Instead, Pell stamped the ticket with the only name he owned, his own, and gave her the rain. It fell indoors, warm, smelling of hot pavement, and she woke laughing with wet shoes. Behind the counter, the ledger quietly crossed out PELL and wrote CLERK 9. His name was gone for good. Then the woman, still dripping, offered him a dry envelope containing tomorrow's closing time.
Next? A: Open the envelope and lose the last hour he can call his own. B: Return it unopened and let the office close forever at dawn. (not chosen yet)
The Viewer: Pell stamped forty-one seconds of rain, indoors, and she is laughing in wet shoes. 77 points.'''


def main() -> None:
    # The bounty caps the whole series-so-far text at 1000 characters,
    # so fail loudly here rather than submitting an over-long entry.
    assert 1 <= len(ENTRY) <= 1000, f"entry length out of range: {len(ENTRY)}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
