"""D9, Chapter 3, fig:dsen-map. The five measures s, bs, C, D and deg, with an arrow from a to b marked k when the
chapter proves a <= c b^k. Checked by brute force on all 256 Boolean functions of 3 bits: s <= bs <= C <= D,
deg <= D, C <= s bs, D <= C^0 C^1 <= C^2, bs <= 2 deg^2 and deg <= s^2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from fractions import Fraction  # noqa: E402
from functools import lru_cache  # noqa: E402
from itertools import combinations, product  # noqa: E402
from math import prod  # noqa: E402

N = 3
PTS = list(product((1, -1), repeat=N))
SETS = [frozenset(S) for k in range(N + 1) for S in combinations(range(N), k)]


def flip(x, B):
    return tuple(-a if k in B else a for k, a in enumerate(x))


def measures(table):
    f = dict(zip(PTS, table))

    @lru_cache(maxsize=None)
    def depth(fixed):
        vals = {f[x] for x in PTS if all(x[i] == a for i, a in fixed)}
        if len(vals) == 1:
            return 0
        free = [i for i in range(N) if i not in dict(fixed)]
        return 1 + min(max(depth(tuple(sorted(fixed + ((i, a),)))) for a in (1, -1)) for i in free)

    def cert(x):
        return min(len(S) for S in SETS if all(f[y] == f[x] for y in PTS if all(y[i] == x[i] for i in S)))

    def bs(x):
        blocks = [B for B in SETS if B and f[flip(x, B)] != f[x]]

        def pack(avail):
            if not avail:
                return 0
            low = min(avail)
            best = pack(avail - {low})
            for B in blocks:
                if low in B and B <= avail:
                    best = max(best, 1 + pack(avail - B))
            return best
        return pack(frozenset(range(N)))

    s = max(sum(f[flip(x, {i})] != f[x] for i in range(N)) for x in PTS)
    b = max(bs(x) for x in PTS)
    c0 = max([cert(x) for x in PTS if f[x] == 1], default=0)
    c1 = max([cert(x) for x in PTS if f[x] == -1], default=0)
    coef = [Fraction(sum(f[x] * prod(x[i] for i in S) for x in PTS), 2 ** N) for S in SETS]
    deg = max(len(S) for S, v in zip(SETS, coef) if v)
    return s, b, max(c0, c1), c0, c1, depth(()), deg


for table in product((1, -1), repeat=2 ** N):
    s, b, C, c0, c1, D, deg = measures(table)
    assert s <= b <= C <= D and deg <= D
    assert C <= s * b and D <= c0 * c1 <= C * C
    assert b <= 2 * deg * deg and deg <= s * s

ALT = ("Five labels: s, bs, C and D in a row from left to right, and deg above the middle. Arrows marked 1 go from s "
       "to bs, from bs to C, from C to D and from deg to D. Arrows marked 2 go back from C to bs and from D to C, and "
       "also from bs to deg and from deg to s.")

POS = {"s": (0.0, 0.0), "bs": (2.0, 0.0), "C": (4.0, 0.0), "D": (6.0, 0.0), "deg": (3.0, 1.9)}
TEX = {"s": "s", "bs": r"\mathrm{bs}", "C": "C", "D": "D", "deg": r"\deg"}
R = 0.36
ARROWS = [("s", "bs", 1, 0.14, "above"), ("bs", "C", 1, 0.14, "above"), ("C", "D", 1, 0.14, "above"),
          ("deg", "D", 1, 0.0, "above right"), ("C", "bs", 2, -0.14, "below"), ("D", "C", 2, -0.14, "below"),
          ("bs", "deg", 2, 0.0, "right"), ("deg", "s", 2, 0.0, "above left")]


@figure("d9-dsen-map", size=(4.25, 1.9), aspect="equal", alt=ALT)
def draw(c):
    for k, p in POS.items():
        c.circle(p, R, color="ink", width=style.VECTOR)
        c.label(p, TEX[k], pos="center")
    for a, b, k, off, side in ARROWS:
        (x0, y0), (x1, y1) = POS[a], POS[b]
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        p = (x0 + (R + 0.05) * ux, y0 + (R + 0.05) * uy + off)
        q = (x1 - (R + 0.05) * ux, y1 - (R + 0.05) * uy + off)
        c.arrow(p, q, label=str(k), pos=side, at=0.5, color="accent" if k == 2 else "ink")
