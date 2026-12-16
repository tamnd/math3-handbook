"""F2, Chapter 9, fig:dfn-interpretation. The pairs (a, b) of natural numbers with a, b <= 4, grouped by the formula
x1 + y2 = x2 + y1 into diagonals; each diagonal is one class and carries the integer a - b at its end.

The program checks that two drawn pairs are equivalent under the formula exactly when they lie on the same diagonal.
"""

import itertools

from mhb.figlib import FULL, figure

G = range(5)
PAIRS = list(itertools.product(G, G))
assert all(((a + d) == (b + c)) == (a - b == c - d) for (a, b), (c, d) in itertools.product(PAIRS, PAIRS))

ALT = ("A grid of points (a, b) for a and b from 0 to 4, with a to the right and b upward. Grey lines join the points "
       "on each diagonal where a minus b is constant. Each diagonal ends at a number from minus 4 to 4, the integer a "
       "minus b. The diagonal of 1, through (1, 0), (2, 1), (3, 2), (4, 3), is drawn in accent. A note says that the "
       "formula x1 plus y2 equals x2 plus y1 groups the pairs.")

H_IN = 1.75


@figure("f2-dfn-interpretation", size=(FULL, H_IN), alt=ALT)
def interpretation(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    ox, oy, s = 3.0, 0.55, 0.7
    P = lambda a, b: (ox + a * s, oy + b * s)
    c.arrow(P(-0.3, 0), P(5.0, 0), color="muted", width=0.4, label=r"a", pos="right")
    c.arrow(P(0, -0.3), P(0, 5.0), color="muted", width=0.4, label=r"b", pos="above")
    for k in range(-4, 5):
        pts = [(a, a - k) for a in G if 0 <= a - k <= 4]
        col = "accent" if k == 1 else "muted"
        if len(pts) > 1:
            c.segment(P(*pts[0]), P(*pts[-1]), color=col, width=0.8 if k == 1 else 0.4)
        end = pts[-1]
        if k == -4:
            at = (end[0] - 0.45, end[1])
        elif k < 0:
            at = (end[0], end[1] + 0.4)
        else:
            at = (end[0] + 0.3, end[1] + 0.3)
        c.label(P(*at), rf"{k}", pos="center", size="footnotesize", color=col)
    for a, b in PAIRS:
        c.point(P(a, b), r=1.3, color="accent" if a - b == 1 else "ink")
    xr = ox + 6.0 * s
    c.label((xr, oy + 3.4 * s), r"\varepsilon: \ x_1 + y_2 = x_2 + y_1", pos="right", size="footnotesize", gap=0)
    c.label((xr, oy + 2.4 * s), r"h[(a, b)] = a - b", pos="right", size="footnotesize", gap=0, color="accent")
