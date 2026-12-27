"""C7, Chapter 3, fig:spst-karp. A digraph with two cycles, and the table of the walks with exactly k arcs.

The program fills the table for walks from s, computes the largest quotient (d_5(v) - d_k(v)) / (5 - k) for each vertex
with exact fractions, and finds the smallest one. It lists all cycles by search: a, b, c with the mean 5/3 and c, d with
the mean 3/2."""

from fractions import Fraction
from itertools import permutations

from mhb.figlib import FULL, figure, style

V = "sabcd"
ARC = {"sa": 1, "sc": 4, "ab": 2, "bc": 1, "ca": 2, "cd": 1, "dc": 2}
N = len(V)
ROWS = [{v: 0 if v == "s" else None for v in V}]
for k in range(N):
    row = {}
    for v in V:
        come = [ROWS[-1][a[0]] + c for a, c in ARC.items() if a[1] == v and ROWS[-1][a[0]] is not None]
        row[v] = min(come) if come else None
    ROWS.append(row)
assert ROWS[N] == {"s": None, "a": 11, "b": 8, "c": 7, "d": 10}
LARGEST = {v: max(Fraction(ROWS[N][v] - ROWS[k][v], N - k) for k in range(N) if ROWS[k][v] is not None) for v in "abcd"}
assert LARGEST == {"a": 5, "b": Fraction(5, 3), "c": Fraction(3, 2), "d": 5}
MEANS = {}
for k in range(1, N + 1):
    for p in permutations(V, k):
        arcs = [u + v for u, v in zip(p, p[1:] + p[:1])]
        if p[0] == min(p) and all(a in ARC for a in arcs):
            MEANS["".join(p)] = Fraction(sum(ARC[a] for a in arcs), k)
assert MEANS == {"abc": Fraction(5, 3), "cd": Fraction(3, 2)} and min(LARGEST.values()) == min(MEANS.values())

ALT = ("Left: a digraph with the vertices s, a, b, c, d and the arcs s to a with cost 1, s to c 4, a to b 2, b to c 1, c "
       "to a 2, c to d 1 and d to c 2. The two arcs between c and d are thick. Right: a table with the columns s, a, b, c, "
       "d and the rows k = 0 to 5. Row 0: 0, then infinity four times. Row 1: infinity, 1, infinity, 4, infinity. Row 2: "
       "infinity, 6, 3, infinity, 5. Row 3: infinity, infinity, 8, 4, infinity. Row 4: infinity, 6, infinity, 9, 5. Row 5: "
       "infinity, 11, 8, 7, 10. A last row, max, has a dash, 5, 5/3, 3/2 and 5, and 3/2 is shaded.")
R = 0.22
POS = {"s": (0, 0), "a": (1.35, 0.95), "b": (2.7, 0.95), "c": (2.0, -0.5), "d": (3.3, -0.95)}
X0, CW, RH, Y0 = 4.75, 0.62, 0.34, 1.35


def arrow(c, a, shift=0.0, **kw):
    (x0, y0), (x1, y1) = POS[a[0]], POS[a[1]]
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    r, nx, ny = R + 0.03, -uy * shift, ux * shift
    p, q = (x0 + r * ux + nx, y0 + r * uy + ny), (x1 - r * ux + nx, y1 - r * uy + ny)
    c.arrow(p, q, **kw)
    return (p[0] + q[0]) / 2, (p[1] + q[1]) / 2


def show(x):
    return r"\infty" if x is None else str(x)


@figure("c7-spst-karp", size=(FULL, 2.1), alt=ALT)
def karp(c):
    side = {"sa": "above left", "sc": "below left", "ab": "above", "bc": "right", "ca": "left", "cd": "below left",
            "dc": "above right"}
    for a, w in ARC.items():
        best = a in ("cd", "dc")
        m = arrow(c, a, shift=-0.08 if best else 0.0, color="accent" if best else "ink", width=1.6 if best else 0.7)
        c.label(m, str(w), pos=side[a], size="scriptsize", gap=2.5)
    for v, p in POS.items():
        c.circle(p, R, color="ink", fill="white", width=0.7)
        c.label(p, v, pos="center", size="footnotesize")
    c.label((X0 - 0.75, Y0), "k", pos="center", size="footnotesize")
    for i, v in enumerate(V):
        c.label((X0 + i * CW, Y0), v, pos="center", size="footnotesize")
    c.segment((X0 - 1.0, Y0 - RH / 2), (X0 + 4.5 * CW, Y0 - RH / 2), width=style.AXIS)
    for k, row in enumerate(ROWS):
        y = Y0 - (k + 1) * RH
        c.label((X0 - 0.75, y), str(k), pos="center", size="footnotesize")
        for i, v in enumerate(V):
            c.label((X0 + i * CW, y), show(row[v]), pos="center", size="footnotesize")
    y = Y0 - 7.1 * RH
    c.segment((X0 - 1.0, y + 0.55 * RH), (X0 + 4.5 * CW, y + 0.55 * RH), width=style.AXIS)
    c.label((X0 - 0.75, y), r"\max", pos="center", size="footnotesize")
    c.region([(X0 + 2.55 * CW, y - 0.5 * RH), (X0 + 3.45 * CW, y - 0.5 * RH), (X0 + 3.45 * CW, y + 0.5 * RH),
              (X0 + 2.55 * CW, y + 0.5 * RH)], k=0.75)
    for i, t in enumerate(["-", "5", "5/3", "3/2", "5"]):
        c.label((X0 + i * CW, y), t, pos="center", size="footnotesize")
