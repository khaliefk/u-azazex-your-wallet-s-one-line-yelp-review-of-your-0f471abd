#!/usr/bin/env python3
"""Entry for Your Wallet's One-Line Yelp Review of Your Spending."""

import os
import sys

ENTRY = "★★☆☆☆ Started at five: minus one for $12.99/mo cloud storage full of screenshots, minus two for the 1:47 a.m. $63 mini waffle maker 'for guests' we never host. I can't zip shut over its receipt."

# The load-bearing segments, in the order the review needs them:
# the star rating, the five-star start, the subscription deduction,
# the impulse-buy deduction, the closing sting, and the wallet-body
# detail. The arithmetic audits itself: 5 - 1 - 2 = 2, the stars shown.
STARS = "★★☆☆☆"
START = "Started at five"
SUBSCRIPTION = "minus one for $12.99/mo cloud storage full of screenshots"
IMPULSE = "minus two for the 1:47 a.m. $63 mini waffle maker"
STING = "'for guests' we never host"
WALLET_DETAIL = "I can't zip shut over its receipt"

REQUIRED = (STARS, START, SUBSCRIPTION, IMPULSE, STING, WALLET_DETAIL)


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry is %d chars; gate is 1-199" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not carry control characters")
    if "  " in text:
        raise ValueError("entry must not carry doubled spaces")
    if not text.startswith(STARS + " "):
        raise ValueError("entry must open with its star rating")
    if not text.endswith("."):
        raise ValueError("entry must end as one finished sentence")
    position = -1
    for segment in REQUIRED:
        found = text.find(segment, position + 1)
        if found < 0:
            raise ValueError("entry must carry, in order, the segment: %s" % segment)
        position = found
    text.encode("utf-8")
    return text


def main():
    check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print("entry ready: %d chars at %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
