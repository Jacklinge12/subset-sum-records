# Checks the sets in sets21-30.txt (2^n is too many subset sums to enumerate for n up to 30).
# Method: Bohman's smooth-vector lemma (T. Bohman, Electron. J. Combin. 5 (1998) #R3, Lemma 1.1).
# For S = {a_1 > ... > a_n} with difference vector d = (a_1 - a_2, ..., a_{n-1} - a_n, a_n), S has two different
# subsets with equal sums  <=>  some nonzero integer vector v with |v(1)| <= 1 and |v(i) - v(i+1)| <= 1 has v . d = 0.
# The search runs over v from the top coordinate down, pruned by the exact bound
#   |sum_{j<i} v(j) d(j)| <= sum_{j<i} min(j, |v(i)| + i - j) d(j),
# and finishes with a table of all sums over smooth prefixes v(1..L).
# Usage: python verify_smooth.py [file]   (default sets21-30.txt; takes a few minutes in total)
import sys
sys.setrecursionlimit(100000)

def check(a, L=14):
    a = sorted(a, reverse=True); n = len(a)
    assert len(set(a)) == n and a[-1] > 0
    d = [None] + [a[i] - a[i + 1] for i in range(n - 1)] + [a[n - 1]]
    L = min(L, n - 1)
    cur = {v1: ({v1 * d[1]}, {v1 * d[1]} if v1 else set()) for v1 in (-1, 0, 1)}
    for i in range(2, L + 1):
        nxt = {}
        for vp, (sall, snz) in cur.items():
            for vi in (vp - 1, vp, vp + 1):
                if abs(vi) > i: continue
                A, Z = nxt.setdefault(vi, (set(), set()))
                A.update(s + vi * d[i] for s in sall)
                Z.update(s + vi * d[i] for s in (sall if vi else snz))
        cur = nxt
    table = cur
    def bound(i, vi): return sum(min(j, abs(vi) + i - j) * d[j] for j in range(1, i))
    B = {}
    def search(i, vi, T, nonzero):
        if i == L + 1:
            for vL in (vi - 1, vi, vi + 1):
                if vL in table:
                    A, Z = table[vL]
                    if -T in (A if nonzero else Z): return True
            return False
        for vn in (vi - 1, vi, vi + 1):
            if abs(vn) > i - 1: continue
            key = (i - 1, abs(vn))
            if key not in B: B[key] = bound(i - 1, vn)
            T2 = T + vn * d[i - 1]
            if abs(T2) > B[key]: continue
            if search(i - 1, vn, T2, nonzero or vn != 0): return True
        return False
    for vn in range(0, n + 1):  # v -> -v symmetry: v(n) >= 0
        T = vn * d[n]
        if abs(T) > bound(n, vn): continue
        if search(n, vn, T, vn != 0): return False
    return True

ok = True
for line in open(sys.argv[1] if len(sys.argv) > 1 else 'sets21-30.txt'):
    if line.startswith('#') or not line.strip(): continue
    head, _, body = line.partition(':'); n, mx = map(int, head.split()); S = list(map(int, body.split()))
    good = len(S) == n and max(S) == mx and check(S)
    ok &= good
    print(n, mx, 'sum-distinct' if good else 'FAILED')
print('all sets verified' if ok else 'SOME SET FAILED')
