"""N16, Chapter 7, fig:kpm-periodogram. The periodograms of the three sequences of the opening for N = 1024.

The points are j/2048 with 0 <= j <= 1024. The coin comes from the generator SplitMix64 with the seed 7, as in the Go
package. The program asserts that each mean over the 2048 points is 1, and the largest values in the table of the text.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N, K = 1024, 2048
MASK = (1 << 64) - 1


def coin(seed, n):
    out = []
    for _ in range(n):
        seed = (seed + 0x9E3779B97F4A7C15) & MASK
        z = seed
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        out.append(1 if ((z ^ (z >> 31)) >> 63) == 0 else -1)
    return out


def transform(a):
    n = len(a)
    if n == 1:
        return list(a)
    e, o = transform(a[::2]), transform(a[1::2])
    w = [cmath.exp(-2j * math.pi * j / n) * o[j] for j in range(n // 2)]
    return [e[j] + w[j] for j in range(n // 2)] + [e[j] - w[j] for j in range(n // 2)]


def periodogram(s):
    return [abs(z) ** 2 / len(s) for z in transform(s + [0] * (K - len(s)))]


ALPHA = (math.sqrt(5) - 1) / 2
DATA = [periodogram([1 if (k * ALPHA) % 1 < 0.5 else -1 for k in range(N)]),
        periodogram(coin(7, N)),
        periodogram([(-1) ** bin(k).count("1") for k in range(N)])]
TOP = [max(p) for p in DATA]
for p in DATA:
    assert abs(sum(p) / K - 1) < 1e-9
assert abs(TOP[0] - 391.1) < 0.1 and abs(TOP[2] - 55.02) < 0.01

ALT = ("Three graphs over x from 0 to 1/2. Left, one very high peak of the height 391 near 0.38 and a few low ones. "
       "Middle, a dense comb of irregular lines up to about 10 over the whole interval. Right, groups of thin peaks, the "
       "highest of the height 55 near 1/3, with low gaps between the groups.")


@figure("n16-kpm-periodogram", size=(FULL * 0.95, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def periodograms(a, b, c):
    for p, v, ticks in zip((a, b, c), DATA, ((200, 400), (4, 8), (25, 50))):
        top = max(max(v), ticks[-1])
        p.axes(0, 0.52, 0, top * 1.06, xlabel="x", ylabel="", xticks=[0.25, 0.5], xticklabels=[r"\tfrac14", r"\tfrac12"],
               yticks=list(ticks), yticklabels=[str(t) for t in ticks], origin=(0, 0), zero="0", over=0.0)
        p.polyline([(j / K, v[j]) for j in range(K // 2 + 1)], color="accent", width=0.45)
