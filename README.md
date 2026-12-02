# New upper bounds for the Erdős distinct subset sums problem (OEIS A276661)

[OEIS A276661](https://oeis.org/A276661) asks for the least k such that some n-element subset of {1, ..., k} has all of its 2^n subset sums distinct ([Erdős Problem #1](https://www.erdosproblems.com/1)). Exact values are known only up to n = 10.

This repository gives explicit sum-distinct sets that improve the best known upper bounds for n = 14 to 20 (below) and n = 21 to 30 (further down):

| n  | previous bound (Z. Sharp, Oct 2026) | new bound |
|----|------:|------:|
| 14 | 4403   | **4384**   |
| 15 | 8635   | **8570**   |
| 16 | 16946  | **16795**  |
| 17 | 33280  | **33209**  |
| 18 | 65412  | **65222**  |
| 19 | 129517 | **128130** |
| 20 | 256715 | **253946** |

The sets are in [`sets.txt`](sets.txt).

## Checking them

```
python verify.py
```

The script enumerates all 2^n subset sums of each set and confirms that they are pairwise distinct (about a second in total).

## How they were found

Each set has the form {u(n) − u(i) : 0 ≤ i < n}, where u(0..8) is a fixed seed and each later u(k) is chosen greedily by the search program, in the spirit of the Conway–Guy sequence but with a different start.

- Seed 0, 34, 51, 58, 68, 69, 78, 87, 116, continuing 198, 345, 621, 1164, 2250, 4384, 8570, 16795, gives the sets for n = 14..16.
- Seed 0, 39, 59, 69, 71, 78, 79, 87, 103, continuing 206, 353, 637, 1196, 2314, 4422, 8638, 16923, 33209, 65222, 128130, 253946, gives the sets for n = 17..20.

The seeds were found by computer search (an AI coding agent running a search over seeds); every set was checked independently by full enumeration of its subset sums.

## New bounds for n = 21..30

The seed 0, 39, 59, 69, 71, 78, 79, 87, 103 that gives n = 17..20, continued greedily, also gives sum-distinct sets for n = 21..30 below every bound we could find in the literature:

| n | Conway–Guy (A005318) | best Lunnon/Bohman family set | Sharp n=20 set doubled | new bound |
|----|------:|------:|------:|------:|
| 21 | 530356 | 513416 | 513430 | **503470** |
| 22 | 1051905 | 1018136 | 1026860 | **998302** |
| 23 | 2095003 | 2019200 | 2053720 | **1979681** |
| 24 | 4172701 | 4004869 | 4107440 | **3926153** |
| 25 | 8311101 | 7958122 | 8214880 | **7787084** |
| 26 | 16554194 | 15816725 | **15508946** |
| 27 | 32973536 | 31501023 | **30889762** |
| 28 | 65679652 | 62741841 | **61525578** |
| 29 | 130828948 | 124967921 | **122547686** |
| 30 | 261127540 | 248913254 | **244097070** |

For n = 26..30 these are superseded by the section below. The sets are in [`sets21-30.txt`](sets21-30.txt) (same format as `sets.txt`); the chain continues 503470, 998302, 1979681, 3926153, 7787084, 15508946, 30889762, 61525578, 122547686, 244097070.

Comparison sources:
- Conway–Guy: OEIS [A005318](https://oeis.org/A005318) and M. S. Branicky's table of Conway–Guy sets for n = 1..100 in [A276661](https://oeis.org/A276661/a276661.txt).
- Lunnon (Math. Comp. 50 (1988), 297–320) and Bohman: T. Bohman, *A construction for sets of integers with distinct subset sums*, Electron. J. Combin. 5 (1998) #R3, Section 2. Its family of difference vectors d_n, d'_n contains the Conway–Guy sequence and Lunnon's four sequences. The column gives, for each set size, the smallest maximum over all members of that family (n ≤ 14, both versions); the best are d'_2 for n ≤ 24 and d_3 / d'_3 above that.
- Z. Sharp's witness sets in [A276661](https://oeis.org/A276661/a276661_1.txt) stop at n = 20; doubling (S → {1} ∪ 2S) gives the column shown.

`python verify_smooth.py` checks the n = 21..30 sets in a few seconds with Bohman's smooth-vector criterion (EJC 5 (1998) #R3, Lemma 1.1), since enumerating 2^30 subset sums is too slow in Python. The n = 21..26 sets were also checked by direct enumeration (a bitset of all subset sums) and by a meet-in-the-middle check, and all ten by a separate exact chain-criterion program.

## New bounds for n = 26..40 (third seed; superseded by the fourth seed below)

A third seed, 0, 312, 472, 530, 552, 559, 568, 588, 624, 632, 696, continued greedily up to n = 26 and then by the Conway–Guy/Bohman-style rule u(j+1) = 2u(j) − u(j−r), gives smaller sets for every n from 26 to 40:

| n | Conway–Guy | best Lunnon/Bohman family | new bound |
|----|------:|------:|------:|
| 26 | 16554194 | 15816725 | **15505166** |
| 27 | 32973536 | 31501023 | **30750213** |
| 28 | 65679652 | 62741841 | **60989575** |
| 29 | 130828948 | 124967921 | **121468299** |
| 30 | 261127540 | 248913254 | **241933046** |
| 31 | 521203175 | 495798836 | **481877138** |
| 32 | 1040311347 | 987576672 | **959811020** |
| 33 | 2076449993 | 1967178768 | **1911803184** |
| 34 | 4144588885 | 3926382960 | **3808101202** |
| 35 | 8272623576 | 7836949195 | **7585452191** |
| 36 | 16512273616 | 15642397367 | **15140154169** |
| 37 | 32958867580 | 31222052893 | **30219318763** |
| 38 | 65852055508 | 62319137865 | **60317169227** |
| 39 | 131573282068 | 124389362476 | **120392405408** |
| 40 | 262885436596 | 248282926116 | **240302933678** |

The sets are in [`sets26-40-v2.txt`](sets26-40-v2.txt); `python verify_smooth.py sets26-40-v2.txt` checks them, and they were also checked with a separate exact chain-criterion program (n = 26 also by full enumeration). The comparison columns use the same sources as above.

A second, independent check: `python verify_signed.py sets26-40-v2.txt` writes each element as a = M - w and searches, for every k, for a nonzero signed combination with sum k*M - sum c_i w_i = 0 (all 15 sets pass, about 12 minutes in total).

## Improved bounds for n = 26..40 (fourth seed; supersedes the third-seed table)

The seed 0, 294, 454, 534, 550, 570, 579, 588, 606, 614, 678, continued greedily up to n = 26 and then by the rule u(j+1) = 2u(j) − u(j−r), gives smaller sets than the third seed for every n from 26 to 40:

| n | Conway–Guy | best Lunnon/Bohman family | chain C (v2) | chain D (v3) |
|----|------:|------:|------:|------:|
| 26 | 16554194 | 15816725 | 15505166 | **15483154** |
| 27 | 32973536 | 31501023 | 30750213 | **30706585** |
| 28 | 65679652 | 62741841 | 60989575 | **60903067** |
| 29 | 130828948 | 124967921 | 121468299 | **121296031** |
| 30 | 261127540 | 248913254 | 241933046 | **241589954** |
| 31 | 521203175 | 495798836 | 481877138 | **481193790** |
| 32 | 1040311347 | 987576672 | 959811020 | **958449928** |
| 33 | 2076449993 | 1967178768 | 1911803184 | **1909092108** |
| 34 | 4144588885 | 3926382960 | 3808101202 | **3802701062** |
| 35 | 8272623576 | 7836949195 | 7585452191 | **7574695539** |
| 36 | 16512273616 | 15642397367 | 15140154169 | **15118684493** |
| 37 | 32958867580 | 31222052893 | 30219318763 | **30176465919** |
| 38 | 65852055508 | 62319137865 | 60317169227 | **60231635807** |
| 39 | 131573282068 | 124389362476 | 120392405408 | **120221681660** |
| 40 | 262885436596 | 248282926116 | 240302933678 | **239962169530** |

The sets are in [`sets26-40-v3.txt`](sets26-40-v3.txt); `python verify_smooth.py sets26-40-v3.txt` checks them. They were also checked with a separate exact chain-criterion program.

Also checked independently with `python verify_signed.py sets26-40-v3.txt` (all 15 pass).
