#!/usr/bin/env python3
"""Check a Pix "copia e cola" code read from stdin, without printing it.

Usage: pbpaste | python3 -I check_pix.py <expected amount, e.g. 1234.56>
       pbpaste | python3 -I check_pix.py --dynamic
Exit 0 only if the code is well formed, its CRC matches and the amount matches.
--dynamic is for URL-based codes, which carry no amount: only the CRC is checked.
"""
import sys
from decimal import Decimal


def crc16(data):
    crc = 0xFFFF
    for byte in data.encode():
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021 if crc & 0x8000 else crc << 1) & 0xFFFF
    return "%04X" % crc


def fields(code):
    found, i = {}, 0
    while i + 4 <= len(code):
        size = int(code[i + 2:i + 4])
        found[code[i:i + 2]] = code[i + 4:i + 4 + size]
        i += 4 + size
    return found


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    code = sys.stdin.read().strip()
    if not code.startswith("000201"):
        sys.exit("FAIL: clipboard does not hold a Pix code")
    if crc16(code[:-4]) != code[-4:].upper():
        sys.exit("FAIL: CRC mismatch (truncated or altered code)")
    amount = fields(code).get("54")
    if sys.argv[1] == "--dynamic":
        if amount is not None:
            sys.exit("FAIL: the code carries an amount; pass the expected amount")
        print("OK: valid Pix code (CRC), no amount inside")
        return
    if amount is None:
        sys.exit("FAIL: the code carries no amount; check it on the page")
    if Decimal(amount) != Decimal(sys.argv[1]):
        sys.exit(f"FAIL: code amount {amount}, expected {sys.argv[1]}")
    print(f"OK: valid Pix code, amount {amount}")


if __name__ == "__main__":
    main()
