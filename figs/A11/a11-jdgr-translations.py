"""A11, Chapter 3, fig:jdgr-translations. Left and right multiplication commute in the group of maps t -> at + b.

The group is the set of pairs (a, b) with a != 0 and the product (a, b)(c, d) = (ac, ad + b), the composition of
the maps t -> at + b. The program checks this composition rule on sample values, and it checks that the four points
x, xg, h^-1 x and h^-1 x g of the picture satisfy (h^-1 x) g = h^-1 (x g), the associative law behind the identity
lambda_h rho_g = rho_g lambda_h on functions.
"""

import math

from mhb.figlib import FULL, figure


def mul(p, q):
    return (p[0] * q[0], p[0] * q[1] + p[1])


def act(p, t):
    return p[0] * t + p[1]


for p, q, t in [((2.0, 1.0), (0.5, -3.0), 0.7), ((-1.0, 0.2), (3.0, 1.0), -2.0)]:
    assert math.isclose(act(mul(p, q), t), act(p, act(q, t)))

X = (1.0, 0.5)
G = (2.0, 0.4)
HINV = (0.5, -0.6)
XG = mul(X, G)
HX = mul(HINV, X)
HXG = mul(HINV, XG)
assert all(math.isclose(u, v) for u, v in zip(mul(HX, G), HXG))
assert all(math.isclose(u, v) for u, v in zip(XG, (2.0, 0.9)))
assert all(math.isclose(u, v) for u, v in zip(HX, (0.5, -0.35)))
assert all(math.isclose(u, v) for u, v in zip(HXG, (1.0, -0.15)))

ALT = ("A plane with a horizontal axis a and the dashed vertical line a = 0, which is not in the group. Four dots: "
       "x at (1, 0.5), xg at (2, 0.9), h^-1 x at (0.5, -0.35) and h^-1 x g at (1, -0.15). Arrows labelled 'times g' "
       "go from x to xg and from h^-1 x to h^-1 x g; arrows labelled 'h^-1 times' go from x to h^-1 x and from xg to "
       "h^-1 x g.")


def short(p, q, s=0.12):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return (p[0] + s * dx / n, p[1] + s * dy / n), (q[0] - s * dx / n, q[1] - s * dy / n)


@figure("a11-jdgr-translations", size=(FULL * 0.7, 2.2), alt=ALT)
def translations(c):
    c.segment((-0.3, 0), (2.5, 0), color="muted", width=0.5, arrow="->")
    c.segment((0, -0.8), (0, 1.3), color="muted", width=0.5, dash="dashed")
    c.label((2.5, 0), "a", pos="below", gap=3, color="muted")
    c.label((0, 1.3), "a = 0", pos="right", gap=3, color="muted", size="footnotesize")
    for p, q in [(X, XG), (HX, HXG)]:
        a, b = short(p, q)
        c.arrow(a, b, color="accent", width=0.8)
    for p, q in [(X, HX), (XG, HXG)]:
        a, b = short(p, q)
        c.arrow(a, b, color="ink", width=0.8)
    c.point(X, r=2.0)
    c.label(X, "x", pos="above left", gap=4)
    c.point(XG, r=2.0)
    c.label(XG, "xg", pos="above", gap=4)
    c.point(HX, r=2.0)
    c.label(HX, "h^{-1}x", pos="below left", gap=4)
    c.point(HXG, r=2.0)
    c.label(HXG, "h^{-1}xg", pos="below right", gap=4)
    c.label(((X[0] + XG[0]) / 2, (X[1] + XG[1]) / 2), r"\cdot\, g", pos="above", gap=4, color="accent",
            size="footnotesize")
    c.label(((HX[0] + HXG[0]) / 2, (HX[1] + HXG[1]) / 2), r"\cdot\, g", pos="below", gap=4, color="accent",
            size="footnotesize")
    c.label((0.65 * X[0] + 0.35 * HX[0], 0.65 * X[1] + 0.35 * HX[1]), r"h^{-1} \cdot", pos="left", gap=5,
            size="footnotesize")
    c.label(((XG[0] + HXG[0]) / 2, (XG[1] + HXG[1]) / 2), r"h^{-1} \cdot", pos="right", gap=4,
            size="footnotesize")
