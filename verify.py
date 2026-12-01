"""Check that every set in sets.txt is sum-distinct: all 2^n subset sums are different.

Usage: python verify.py [sets.txt]
"""
import sys


def check(elements):
    sums = {0}
    for x in elements:
        shifted = {s + x for s in sums}
        if shifted & sums:
            return False
        sums |= shifted
    return len(sums) == 2 ** len(elements)


def main(path):
    ok = True
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            head, body = line.split(":")
            n, m = map(int, head.split())
            s = list(map(int, body.split()))
            good = (len(s) == n and len(set(s)) == n and min(s) > 0
                    and max(s) == m and check(s))
            ok &= good
            print(f"n={n:2d} max={m:7d} {'OK' if good else 'FAIL'}")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1] if len(sys.argv) > 1 else "sets.txt") else 1)
