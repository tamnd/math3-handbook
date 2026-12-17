"""N10, Chapter 6, fig:rotn-semiconjugacy. The semiconjugacy h of Denjoy's example of fig:rotn-denjoy, the inverse
of the map g of the construction: h(g(theta)) = theta, and h = {n alpha} on the arc I_n.

The graph is drawn through the points (g(theta), theta) on a grid, with the flat steps over I_n for |n| <= 40. The
program checks that h is nondecreasing, that the steps drawn have the total length 1/2 - 2c/43 = 0.4721, since the
lengths l_n with |n| > 40 add up to 2c/43, and that the heights of the steps over I_n and I_{n+1} differ by alpha
modulo 1, as h o f = R_alpha o h asks.
"""

import numpy as np
from n10rotn import GOLDEN, denjoy

from mhb.figlib import HALF, figure, style

C = 0.6
THETA, ELL, g = denjoy(GOLDEN, C, 3000)
NG = 40
STEP = sum(ELL[n] for n in range(-NG, NG + 1))
assert abs(STEP - (0.5 - 2 * C / 43)) < 1e-12 and abs(STEP - 0.4721) < 5e-5, STEP
pts = [(float(g(t)), float(t)) for t in np.linspace(0, 1, 2001)[:-1]]
for n in range(-NG, NG + 1):
    s = float(g(THETA[n]))
    pts += [(s, THETA[n]), (s + ELL[n], THETA[n])]
pts.sort()
assert all(q[1] >= p[1] - 1e-12 for p, q in zip(pts, pts[1:]))
# f maps I_n onto I_{n+1}, and h sends them to {n alpha} and {(n + 1) alpha}: the step heights rotate by alpha
for n in range(-NG, NG):
    assert abs((THETA[n] + GOLDEN) % 1 - THETA[n + 1]) < 1e-9
pts.append((1.0, 1.0))

ALT = ("A nondecreasing function from (0, 0) to (1, 1) made of flat steps of many lengths, the longest one at "
       "height 0 starting at x = 0, joined by short steep rises; it looks like the Cantor function.")


@figure("n10-rotn-semiconjugacy", size=(HALF, 2.4), aspect="auto", alt=ALT)
def semiconjugacy(c):
    c.view(-0.12, 1.15, -0.12, 1.15)
    c.axes(0, 1, 0, 1, xlabel="x", ylabel="h(x)", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    c.path(pts, color="accent", width=style.CURVE)
