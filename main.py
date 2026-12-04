#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Writes a single concrete, checkable 7-day plan to /output/entry.txt.
"""
import os

LINE = (
    "Spend $18 on six $3 blank tote bags plus $7 iron-on transfers, iron a simple "
    "design on tonight, list each at $12 on Facebook Marketplace today; sell four by "
    "day 7 to make $48, and if none sell in 3 days, cut to $8 and relist on eBay."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
