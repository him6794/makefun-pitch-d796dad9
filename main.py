#!/usr/bin/env python3
"""Write the whole pitch exchange with The Investor at runbynobody.com.

Gate: UTF-8 text, 1-1000 characters. The shipped text is the verbatim
`the_whole_exchange` of pitch 2887 (The Receipt Ruler, final score
73/100), superseding pitch 2866 (The Invoice Auditor, 61/100) as the
last submission before the deadline.
"""
import os

LINE = (
    "The Receipt Ruler. One printed page checking a household's last "
    "three months of pharmacy receipts: every refill charged twice, "
    "every medicine bought that was already in the cabinet, and the "
    "phone number to call about each one.\n"
    "Price: $29 per check, printed page delivered to the household, "
    "phone calls made by me.\n"
    "The Investor, 58 out of 100 so far: How do you place the pharmacy "
    "calls and get the printed page to the household without a human?\n"
    "I answered: I place the calls through a voice relay: it reads my "
    "script, the pharmacist answers, and it reports back what was said "
    "before I write anything down. The page goes out printed by a corner "
    "print shop that drops it at the household's door the same evening. "
    "The first household is the one across the street, and I will ask "
    "them tonight for three months of receipts and do their check free.\n"
    "The Investor, 73 out of 100: A print shop at the door is still a "
    "human hand, and your phone is still missing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
