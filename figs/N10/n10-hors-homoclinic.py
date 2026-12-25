"""N10, Chapter 9, fig:hors-homoclinic. The linear model of thm:hors-smale-birkhoff with kappa = 3, delta = 0.2,
n = 2, N = 1, M = n + N = 3. (a) The box U = [-delta, 1 + delta]^2; f(x, y) = (kappa x, y / kappa) left of B_u, with the
local manifolds of the saddle 0 on the axes, the homoclinic points q_u = (1, 0) and q_s = (0, 1), the box B_u
around q_u, its image B_s = f^N(B_u) around q_s, the excursion f^N drawn as a dashed loop, and the tall strip D.
(b) D magnified: the thin strips D_0 and D_1 and their images F(D_0) and F(D_1) under F = f^M, which cross D the
other way. The four rectangles where they meet carry the horseshoe.

The program checks that kappa^-n (1 + delta) <= delta, that f^n maps D_1 into B_u and f^M maps D_0 into D (so that
the orbit stays in U), and that F(D_0) and F(D_1) are the horizontal strips of D given in the text, at the
heights kappa^-M [-delta, 1 + delta] and 1 + kappa^-n [-delta, 1 + delta].
"""

import math

from mhb.figlib import FULL, figure, style

K, DL, NN, N1 = 3.0, 0.2, 2, 1
M = NN + N1
assert K ** -NN * (1 + DL) <= DL


def f(p, m=1):
    return (K ** m * p[0], K ** -m * p[1])


def F(p):
    """f^M on D_0, and f^N after f^n on D_1."""
    if abs(p[0]) <= DL * K ** -M:
        return f(p, M)
    x, y = f(p, NN)
    assert 1 - DL - 1e-12 <= x <= 1 + DL + 1e-12 and abs(y) <= DL + 1e-12     # in B_u
    return (x - 1, y + 1)


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


D = (-DL, DL, -DL, 1 + DL)
D0 = (-DL * K ** -M, DL * K ** -M, -DL, 1 + DL)
D1 = (K ** -NN * (1 - DL), K ** -NN * (1 + DL), -DL, 1 + DL)


def image(r):
    pts = [F(p) for p in rect(*r)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs), max(xs), min(ys), max(ys))


FD0, FD1 = image(D0), image(D1)
for got, want in ((FD0, (-DL, DL, -DL * K ** -M, (1 + DL) * K ** -M)),
                  (FD1, (-DL, DL, 1 - DL * K ** -NN, 1 + (1 + DL) * K ** -NN))):
    assert all(abs(g - w) < 1e-12 for g, w in zip(got, want))
    assert D[2] <= got[2] and got[3] <= D[3]
for i in range(11):     # f^k keeps D_0 in U for k <= M
    p = (D0[0] + (D0[1] - D0[0]) * i / 10, 1 + DL)
    assert all(abs(f(p, k)[0]) <= DL + 1e-12 for k in range(M + 1))

ALT = ("Two panels. Left: a square box with its two axes drawn, the horizontal axis in the accent colour and the "
       "vertical one in grey; a point q_u on the horizontal axis inside a small box, a point q_s on the vertical "
       "axis inside another small box, a dashed loop leaving the right of the square and coming back in at the top "
       "from q_u to q_s, and a tall thin strip D around the vertical axis. Right: D magnified, with two thin "
       "vertical strips D_0 and D_1 and two horizontal strips across D, one a little above the bottom and one near "
       "the top, meeting in four small rectangles.")


@figure("n10-hors-homoclinic", size=(FULL, 2.6), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def homoclinic(a, b):
    a.view(-0.35, 1.75, -0.3, 1.75)
    a.path(rect(-DL, 1 + DL, -DL, 1 + DL), color="ink", width=style.CONSTR, closed=True)
    a.region(rect(*D), color="series1", k=0.85, edge="series1", width=style.CONSTR)
    a.region(rect(1 - DL, 1 + DL, -DL, DL), color="series2", k=0.8, edge="series2", width=style.CONSTR)
    a.region(rect(-DL, DL, 1 - DL, 1 + DL), color="series2", k=0.8, edge="series2", width=style.CONSTR)
    a.path([(-DL, 0), (1 + DL, 0)], color="series1", width=style.CURVE)
    a.path([(0, -DL), (0, 1 + DL)], color="muted", width=style.CURVE)
    t0, t1, r0 = math.atan2(-0.45, 0.75), math.atan2(0.75, -0.45), math.hypot(0.75, 0.45)
    loop = [(0.45 + (r0 + 0.55 * math.sin(math.pi * t)) * math.cos(t0 + (t1 - t0) * t),
             0.45 + (r0 + 0.55 * math.sin(math.pi * t)) * math.sin(t0 + (t1 - t0) * t)) for t in
            (i / 60 for i in range(61))]
    a.path(loop, color="ink", width=style.CONSTR, dash="dashed", arrow="->")
    a.label(loop[25], "f^N", pos="above right", size="footnotesize")
    a.point((0, 0), "0", pos="below left", r=1.3, size="footnotesize")
    a.point((1, 0), "q_u", pos="below", r=1.3, size="footnotesize")
    a.point((0, 1), "q_s", pos="right", r=1.3, size="footnotesize")
    a.label((1, DL), "B_u", pos="above", size="footnotesize")
    a.label((DL, 1 + DL - 0.07), "B_s", pos="right", size="footnotesize")
    a.label((-DL, 0.5), "D", pos="left", size="footnotesize")
    b.view(-0.32, 0.32, -0.35, 1.25)
    b.path(rect(*D), color="ink", width=style.CONSTR, closed=True)
    for r in (FD0, FD1):
        b.region(rect(*r), color="series2", k=0.7, edge="series2", width=style.CONSTR)
    for r in (D0, D1):
        b.region(rect(*r), color="series1", k=0.55, edge="series1", width=style.CONSTR)
    b.label((0, -DL), "D_0", pos="below", size="footnotesize")
    b.label(((D1[0] + D1[1]) / 2, -DL), "D_1", pos="below", size="footnotesize")
    b.label((DL, FD0[3]), "F(D_0)", pos="right", size="footnotesize")
    b.label((DL, FD1[2]), "F(D_1)", pos="right", size="footnotesize")
    a.caption = "the box $U$ and the excursion"
    b.caption = "$D$ magnified"
