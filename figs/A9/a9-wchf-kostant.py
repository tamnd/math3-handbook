"""A9, Chapter 12, fig:wchf-kostant. The ways to write alpha_1 + alpha_2 and 2 alpha_1 + 2 alpha_2 as sums of positive roots.

The program lists the families of coefficients on the three positive roots of A_2, and checks that there are two and three.
"""

import math

from mhb.figlib import FULL, figure

S = 0.62
A1, A2 = (S, 0.0), (-0.5 * S, S * math.sqrt(3) / 2)
VEC = {"a": A1, "b": A2, "t": (A1[0] + A2[0], A1[1] + A2[1])}


def ways(n):
    """The families (i, j, k) with i alpha_1 + j alpha_2 + k (alpha_1 + alpha_2) = n alpha_1 + n alpha_2."""
    return [(n - k, n - k, k) for k in range(n, -1, -1)]


assert ways(1) == [(0, 0, 1), (1, 1, 0)] and ways(2) == [(0, 0, 2), (1, 1, 1), (2, 2, 0)]
ALT = ("Five paths of arrows from 0. The first two end at alpha_1 + alpha_2: one arrow alpha_1 + alpha_2, or alpha_1 and "
       "then alpha_2. The other three end at 2 alpha_1 + 2 alpha_2: two arrows alpha_1 + alpha_2, or one of them after "
       "alpha_1 and alpha_2, or two arrows alpha_1 and then two arrows alpha_2.")
NAME = {"a": r"\alpha_1", "b": r"\alpha_2", "t": r"\alpha_1 + \alpha_2"}


@figure("a9-wchf-kostant", size=(FULL, 2.3), alt=ALT)
def kostant(c):
    x0 = (0.0, 1.05, 2.75, 4.0, 5.45)
    for ox, (n, fam) in zip(x0, [(1, f) for f in ways(1)] + [(2, f) for f in ways(2)]):
        i, j, k = fam
        p = (ox, 0.0)
        for s in "a" * i + "b" * j + "t" * k:
            q = (p[0] + VEC[s][0], p[1] + VEC[s][1])
            c.arrow(p, q, color="accent" if s == "t" else "ink", width=1.5)
            p = q
        end = (ox + n * VEC["t"][0], n * VEC["t"][1])
        assert math.dist(p, end) < 1e-9
        c.point((ox, 0), r=2.4)
        c.point(end, r=2.4, color="accent")
        c.label((ox, 0), "0", pos="left", size="footnotesize", gap=4)
        if i:
            c.label((ox + i * A1[0] / 2, 0), ("2" if i == 2 else "") + NAME["a"], pos="below", size="footnotesize", gap=5)
            c.label((ox + i * A1[0] + j * A2[0] / 2, j * A2[1] / 2), ("2" if j == 2 else "") + NAME["b"], pos="right", size="footnotesize", gap=5)
        if k:
            q = (ox + i * A1[0] + j * A2[0] + k * VEC["t"][0] / 2, j * A2[1] + k * VEC["t"][1] / 2)
            text = f"2({NAME['t']})" if k == 2 else NAME["t"]
            c.label(q, text, pos="above left" if not i else "left", size="footnotesize", gap=5, color="accent")
