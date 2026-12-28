"""G14, Chapter 6, fig:rrcv-delta. Four singular points of plane curves and the number delta.

The program finds delta as the number of the powers that the ring of the curve misses in its normalization: it works
with the branches as power series up to the order N and counts the dimension of the span of the monomials.
"""

from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

N = 9


def power(p, n):
    out = np.zeros(N, dtype=int)
    out[0] = 1
    for _ in range(n):
        out = np.convolve(out, p)[:N]
    return out


def delta(branches):
    """The codimension of the span of the x^i y^j in the product of the rings k[t]/(t^N) of the branches."""
    rows = []
    for i, j in product(range(N), repeat=2):
        rows.append(np.concatenate([np.convolve(power(x, i), power(y, j))[:N] for x, y in branches]))
    return N * len(branches) - np.linalg.matrix_rank(np.array(rows))


def series(**c):
    p = np.zeros(N, dtype=int)
    for k, v in c.items():
        p[int(k[1:])] = v
    return p


T, O = series(t1=1), series()
NODE = delta([(T, T), (T, -T)])
CUSP = delta([(series(t2=1), series(t3=1))])
TACNODE = delta([(T, series(t2=1)), (T, series(t2=-1))])
TRIPLE = delta([(T, O), (T, 2 * T), (T, -2 * T)])
assert (NODE, CUSP, TACNODE, TRIPLE) == (1, 1, 2, 3)
STEP = 3.5

ALT = ("Four small pictures. A node, where a curve crosses itself, with delta = 1. A cusp with delta = 1. A tacnode, two "
       "curves that touch in one point, with delta = 2. Three lines through one point, with delta = 3.")


@figure("g14-rrcv-delta", size=(FULL, 1.7), alt=ALT)
def points(c):
    t = np.linspace(-1.45, 1.45, 121)
    c.polyline([(0.95 * (a * a - 1) + 0.0, 0.95 * a * (a * a - 1)) for a in t], color="series1", width=1.4)
    s = np.linspace(-1.1, 1.1, 81)
    c.polyline([(STEP + 1.1 * a * a - 0.45, a**3) for a in s], color="series1", width=1.4)
    w = np.linspace(-1.2, 1.2, 81)
    for sign, col in ((1, "series1"), (-1, "series2")):
        c.polyline([(2 * STEP + a, sign * 0.85 * a * a) for a in w], color=col, width=1.4)
    for b, col in ((np.pi / 2, "series1"), (np.pi / 6, "series2"), (5 * np.pi / 6, "series3")):
        x, y = 1.3 * np.cos(b), 1.3 * np.sin(b)
        c.segment((3 * STEP - x, -y), (3 * STEP + x, y), color=col, width=1.4)
    for p in ((0, 0), (STEP - 0.45, 0), (2 * STEP, 0), (3 * STEP, 0)):
        c.point(p, color="ink", r=2.6)
    for k, (name, d) in enumerate((("node", NODE), ("cusp", CUSP), ("tacnode", TACNODE), ("triple point", TRIPLE))):
        c.text((k * STEP, -1.5), r"\strut " + name, pos="below", size="small")
        c.label((k * STEP, -2.05), rf"\delta = {d}", pos="below", size="small")
