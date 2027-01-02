"""C21, Chapter 3, fig:nfix-kakutani. Step 2 of the proof of Kakutani's theorem on K = [0, 1].

F(x) = {1} for x < 1/2, F(1/2) = [0, 1] and F(x) = {0} for x > 1/2. For eps = 0.15 the points chosen one after the
other as in Step 1, starting at 0 and always taking the smallest admissible point, are x_j = 0, 0.15, ..., 0.9, and
the choice y_j in F(x_j) is forced: y_j = 1 for x_j < 1/2 and y_j = 0 for x_j > 1/2. The program checks that these
points form an eps-net of [0, 1] in the sense of Step 1, computes g_eps = sum_j phi_j y_j, checks that g_eps - x
changes sign exactly once on a fine grid, finds the fixed point x_eps by bisection, and checks that
|x_eps - 1/2| < eps.
"""

from fractions import Fraction as F

from mhb.figlib import figure

EPS = F(15, 100)
XJ = [j * EPS for j in range(7)]
assert all(b - a >= EPS for a, b in zip(XJ, XJ[1:])) and XJ[-1] + EPS > 1
assert all(min(abs(F(i, 1000) - x) for x in XJ) < EPS for i in range(1001))
YJ = [1 if x < F(1, 2) else 0 for x in XJ]
assert F(1, 2) not in XJ


def g(x):
    psi = [max(0, EPS - abs(x - xj)) for xj in XJ]
    return sum(p * y for p, y in zip(psi, YJ)) / sum(psi)


GRID = [F(i, 400) for i in range(401)]
signs = [g(x) - x > 0 for x in GRID]
assert signs[0] and not signs[-1] and sum(a != b for a, b in zip(signs, signs[1:])) == 1
lo, hi = F(0), F(1)
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if g(mid) > mid else (lo, mid)
XE = float(lo)
assert abs(XE - 0.5) < EPS

ALT = ("The unit square with x on the horizontal axis. The correspondence F in gray is the line at height 1 for x "
       "below 1/2, a vertical segment at x = 1/2, and the line at height 0 for x above 1/2. Dots mark the pairs "
       "(x_j, y_j) for x_j = 0, 0.15, ..., 0.9. An accent curve g_eps falls from 1 to 0 through the middle and "
       "crosses the dashed diagonal y = x at the point x_eps near 1/2.")


@figure("c21-nfix-kakutani", size=(2.9, 2.9), alt=ALT)
def kakutani(p):
    p.view(-0.15, 1.2, -0.15, 1.2)
    p.axes(0, 1, 0, 1, xlabel="x", ylabel="y", xticks=[0, 0.5, 1], yticks=[0, 1],
           xticklabels=["0", r"\frac12", "1"], yticklabels=["0", "1"], over=0.12)
    p.segment((0, 0), (1, 1), color="muted", width=0.6, dash="dashed")
    gray = dict(color="muted", width=2.2)
    p.segment((0, 1), (0.5, 1), **gray)
    p.segment((0.5, 1), (0.5, 0), **gray)
    p.segment((0.5, 0), (1, 0), **gray)
    p.curve([(float(x), float(g(x))) for x in GRID])
    for x, y in zip(XJ, YJ):
        p.point((float(x), y), r=1.6)
    p.point((XE, XE), color="accent", r=2.0)
    p.label((XE, XE), r"x_\varepsilon", pos="right", gap=4, color="accent")
    p.label((0.8, 0.72), "y = x", pos="right", gap=2, size="footnotesize")
    p.label((0.25, 0.88), r"g_\varepsilon", color="accent", gap=0)
