#!/usr/bin/env python3
"""Check a Brazilian bank boleto "linha digitável" (47 digits) read from stdin.

Usage: python3 -I check_boleto.py <expected due date, YYYY-MM-DD>
Exit 0 only if all check digits and the due date match. Prints amount and due date.
"""
import datetime
import re
import sys


def mod10(digits):
    total = 0
    for i, d in enumerate(reversed(digits)):
        n = int(d) * (2 if i % 2 == 0 else 1)
        total += n // 10 + n % 10
    return (10 - total % 10) % 10


def mod11(digits):
    total = sum(int(d) * (2 + i % 8) for i, d in enumerate(reversed(digits)))
    dv = 11 - total % 11
    return 1 if dv in (0, 10, 11) else dv


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    line = re.sub(r"[ .]", "", sys.stdin.read().strip())
    if not re.fullmatch(r"\d{47}", line):
        sys.exit("FAIL: expected 47 digits")
    for start, end in ((0, 9), (10, 20), (21, 31)):
        if mod10(line[start:end]) != int(line[end]):
            sys.exit("FAIL: field check digit mismatch (mistyped or altered)")
    barcode = line[0:4] + line[33:47] + line[4:9] + line[10:20] + line[21:31]
    if mod11(barcode) != int(line[32]):
        sys.exit("FAIL: general check digit mismatch (mistyped or altered)")
    # Due factor restarted at 1000 on 2025-02-22.
    due = datetime.date(2025, 2, 22) + datetime.timedelta(int(line[33:37]) - 1000)
    if due.isoformat() != sys.argv[1]:
        sys.exit(f"FAIL: boleto due date {due}, expected {sys.argv[1]}")
    cents = int(line[37:47])
    print(f"OK: amount {cents // 100}.{cents % 100:02d}, due {due}")


if __name__ == "__main__":
    main()
