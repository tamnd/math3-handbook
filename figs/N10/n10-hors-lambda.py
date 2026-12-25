"""N10, Chapter 9, fig:hors-lambda. The lambda lemma for the linear saddle f(x, y) = (2x, y/2). The segment Delta
from (-1/2, 3/2) to (1/2, 1/2) crosses the stable manifold, the y-axis, at (0, 1). Its image f^n(Delta) is the
segment from (-2^(n-1), 3 2^(-n-1)) to (2^(n-1), 2^(-n-1)): it has the slope -4^-n and crosses the y-axis at 2^-n,
so inside the window [-2, 2] x [-0.25, 1.6] the images flatten onto the unstable manifold, the x-axis.

The program checks the endpoints, the slopes and the crossing heights against the formulas for n = 0, ..., 5.
"""

from mhb.figlib import WIDE, figure, style

P0, P1 = (-0.5, 1.5), (0.5, 0.5)


def f(p, n=1):
    return (2 ** n * p[0], 2 ** -n * p[1])


SEGS = []
for n in range(6):
    p, q = f(P0, n), f(P1, n)
    assert p == (-2 ** (n - 1), 3 * 2 ** (-n - 1)) and q == (2 ** (n - 1), 2 ** (-n - 1))
    slope = (q[1] - p[1]) / (q[0] - p[0])
    assert abs(slope + 4 ** -n) < 1e-15
    assert abs((p[1] + q[1]) / 2 - 2 ** -n) < 1e-15
    SEGS.append((p, q, slope))

ALT = ("A horizontal axis in ink and a vertical axis in grey crossing at a saddle point. A short segment Delta falls "
       "steeply across the vertical axis at height one; its images under the map, labelled f(Delta), f^2(Delta) "
       "and so on, are longer and flatter, cross the vertical axis at heights one half, one quarter, one eighth, "
       "and lie closer and closer to the horizontal axis.")


@figure("n10-hors-lambda", size=(WIDE, 2.1), alt=ALT)
def lam(c):
    c.view(-2.5, 2.75, -0.25, 1.6)
    c.path([(-2.05, 0), (2.05, 0)], color="ink", width=style.CURVE)
    c.path([(0, -0.22), (0, 1.58)], color="muted", width=style.CURVE)
    c.point((0, 0), r=1.3)
    c.label((-2.05, 0), "W^u", pos="left", size="footnotesize")
    c.label((0, 1.58), "W^s", pos="right", size="footnotesize")
    names = ["\\Delta", "f(\\Delta)", "f^2(\\Delta)"]
    for n, (p, q, slope) in enumerate(SEGS):
        if q[0] > 2:     # the part over [-2, 2]
            p, q = (-2.0, 2 ** -n - 2 * slope), (2.0, 2 ** -n + 2 * slope)
        c.path([p, q], color="accent", width=style.CURVE)
        c.point((0, 2 ** -n), r=1.0)
        if n < 3:
            c.label(q, names[n], pos="above right" if n == 1 else "right", size="footnotesize")
