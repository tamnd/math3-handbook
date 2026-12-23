"""G13, Chapter 10, fig:smo-etale. The double cover x^2 = t with and without the point over 0."""

from mhb.figlib import figure

BASE, T = -2.1, 1.44
XS = [i / 40 * 1.55 for i in range(-40, 41)]
ROOTS = [x for x in (-1.2, 1.2) if abs(x * x - T) < 1e-12]
assert len(ROOTS) == 2 and all(abs(2 * x) > 0 for x in ROOTS) and 2 * 0 == 0
ALT = ("Two pictures of the curve x squared = t over the t-line. Two points of the curve lie over one point t of the line. In the "
       "left picture the point over 0 and the point 0 are left out. In the right picture they are present, and the curve has a "
       "vertical tangent at the point over 0.")


@figure("g13-smo-etale", size=(4.25, 2.4), panels=2, alt=ALT)
def etale(a, b):
    for c, whole in ((a, False), (b, True)):
        c.curve([(x * x, x) for x in XS], color="accent")
        c.arrow((-0.7, BASE), (2.9, BASE), color="ink", width=0.7)
        c.label((2.9, BASE), "t", pos="right", gap=3)
        for x in ROOTS:
            c.point((T, x), color="ink")
        c.segment((T, 1.2), (T, BASE), color="muted", width=0.5, dash="dashed")
        c.point((T, BASE), color="ink")
        c.point((0, 0), color="ink", hollow=not whole, r=2.4)
        c.point((0, BASE), color="ink", hollow=not whole, r=2.4)
        c.label((0, BASE), "0", pos="below", gap=5, size="footnotesize")
        if whole:
            c.segment((0, -0.75), (0, 0.75), color="ink", width=1.0)
        c.label((-0.35, 1.45), "x^2 = t", pos="center", size="footnotesize", color="accent")
