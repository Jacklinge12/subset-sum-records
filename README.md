# New upper bounds for the Erdős distinct subset sums problem (OEIS A276661)

[OEIS A276661](https://oeis.org/A276661) asks for the least k such that some n-element subset of {1, ..., k} has all of its 2^n subset sums distinct ([Erdős Problem #1](https://www.erdosproblems.com/1)). Exact values are known only up to n = 10.

This repository gives explicit sum-distinct sets that improve the best known upper bounds for n = 14 to 20:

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
