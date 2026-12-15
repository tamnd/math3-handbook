"""F2, Chapter 8, fig:lsk-los-step. The step for (exists y) phi in the proof of Los's theorem. In each column of
X = ||(exists y) phi[a]|| a witness b(i) is chosen; outside X the value b(i) is arbitrary.

The program takes X = all columns except 1 and 4 and checks that ||phi[a, b]|| contains X, so it lies in U when X does.
"""

from mhb.figlib import FULL, figure

N = 7
X = [i for i in range(N) if i not in (1, 4)]
WIT = {0: 1.9, 2: 1.2, 3: 2.2, 5: 1.6, 6: 2.0}
ARB = {1: 0.8, 4: 1.0}
phi_true = set(WIT)
assert set(X) <= phi_true and set(WIT) == set(X)

ALT = ("Seven columns, then dots. A row of muted points near the bottom marks the parameters a. In five columns, those "
       "of the set X, a filled accent dot marks a chosen witness b of i; in columns 1 and 4, outside X, a hollow dot "
       "marks an arbitrary b of i. A dashed accent polyline joins the dots: the element b. A bar under the columns of X "
       "is labelled X in U. A note says that phi holds at a and b in each column of X, so [b] is a witness in the "
       "ultraproduct.")

H_IN = 1.9


@figure("f2-lsk-los-step", size=(FULL, H_IN), alt=ALT)
def los_step(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx = 0.9, 1.15
    yb, yt = 0.95, H - 0.45
    xs = [x0 + i * dx for i in range(N)]
    for i, x in enumerate(xs):
        c.segment((x, yb), (x, yt), color="muted", width=0.5)
        c.label((x, yt), rf"{i}", pos="above", size="footnotesize")
    c.label((x0 + N * dx - 0.35, (yb + yt) / 2), r"\dots", pos="center", size="small")
    for x in xs:
        c.point((x, yb + 0.3), color="muted")
    c.label((xs[0], yb + 0.3), r"\vec{a}", pos="left", size="footnotesize", color="muted")
    pts = []
    for i, x in enumerate(xs):
        y = yb + (WIT[i] if i in WIT else ARB[i])
        pts.append((x, y))
    c.path(pts, color="accent", width=0.5, dash="dashed")
    for i, p in enumerate(pts):
        c.point(p, color="accent", hollow=i not in WIT)
    c.label(pts[0], r"b", pos="left", size="small", color="accent")
    for i in X:
        c.segment((xs[i] - 0.35, 0.45), (xs[i] + 0.35, 0.45), color="accent", width=1.2)
    c.label((x0 + 3 * dx, 0.15), r"X = \|\exists y \, \varphi[\vec{a}]\| \in U", pos="center", size="footnotesize",
            color="accent")
    xr = x0 + N * dx + 0.2
    c.text((xr, yt - 0.3), "filled: witness", pos="right", size="footnotesize", color="accent")
    c.text((xr, yt - 0.75), "hollow: any value", pos="right", size="footnotesize", color="muted")
    c.label((xr, yb + 0.5), r"\|\varphi[\vec{a}, b]\| \supseteq X", pos="right", size="footnotesize", gap=0)
    c.label((xr, yb - 0.05), r"\text{so } \varphi[[\vec{a}], [b]] \text{ holds}", pos="right", size="footnotesize", gap=0)
