"""D9, Chapter 3, fig:dsen-blocks. The function on six bits that is true (-1) when x_1 = x_2 = -1, or x_3 = x_4 = -1,
or x_5 = x_6 = -1, at the point (1, ..., 1). Checked by brute force: no single bit is sensitive there, the pairs
{1, 2}, {3, 4}, {5, 6} are sensitive blocks, the largest number of disjoint sensitive blocks is 3, and s(f) = 3 at
the point (-1, 1, -1, 1, -1, 1)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from functools import lru_cache  # noqa: E402
from itertools import product  # noqa: E402

N = 6
PAIRS = [(0, 1), (2, 3), (4, 5)]


def f(x):
    return -1 if any(x[i] == -1 and x[j] == -1 for i, j in PAIRS) else 1


def flip(x, B):
    return tuple(-a if k in B else a for k, a in enumerate(x))


def sens(x):
    return sum(f(flip(x, {i})) != f(x) for i in range(N))


def bs(x):
    blocks = [B for B in range(1, 2 ** N) if f(flip(x, {i for i in range(N) if B >> i & 1})) != f(x)]

    @lru_cache(maxsize=None)
    def pack(avail):
        if avail == 0:
            return 0
        low = avail & -avail
        best = pack(avail & ~low)
        for b in blocks:
            if b & low and b & ~avail == 0:
                best = max(best, 1 + pack(avail & ~b))
        return best
    return pack(2 ** N - 1)


ONE = (1,) * N
assert sens(ONE) == 0
assert all(f(flip(ONE, set(p))) != f(ONE) for p in PAIRS)
assert bs(ONE) == 3
assert sens((-1, 1, -1, 1, -1, 1)) == 3
assert max(sens(x) for x in product((1, -1), repeat=N)) == 3

ALT = ("Six dots in a row, labelled x 1 to x 6, each with the value 1 written above it. Three rounded boxes enclose "
       "the pairs x 1 and x 2, x 3 and x 4, x 5 and x 6, and are marked B 1, B 2 and B 3 below.")


@figure("d9-dsen-blocks", size=(3.7, 1.2), aspect="equal", alt=ALT)
def draw(c):
    for i in range(N):
        p = (1.0 * i, 0.0)
        c.point(p, f"x_{i + 1}", pos="below", r=2.2)
        c.label((1.0 * i, 0.12), "1", pos="above", size="footnotesize")
    for k, (i, j) in enumerate(PAIRS):
        c.rounded_rect(i - 0.38, -0.62, j + 0.38, 0.62, 0.2, color="accent", width=style.CURVE)
        c.label(((i + j) / 2, -0.62), f"B_{k + 1}", pos="below", color="accent", size="footnotesize")
