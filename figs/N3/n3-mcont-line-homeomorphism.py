"""N3, Chapter 5, fig:mcont-line-homeomorphism.

The map h(x) = x / (1 - |x|) is a homeomorphism from (-1, 1) onto R. It is continuous and increasing, it tends to
+infinity at 1 and to -infinity at -1, and its inverse is y -> y / (1 + |y|), again continuous.

The method: the program checks on a grid that h is increasing and that the inverse formula undoes h.
"""

from mhb.figlib import FULL, figure


def h(x):
    return x / (1 - abs(x))


def g(y):
    return y / (1 + abs(y))


XS = [-0.999 + 1.998 * k / 2000 for k in range(2001)]
assert all(h(a) < h(b) for a, b in zip(XS, XS[1:]))
assert all(abs(g(h(x)) - x) < 1e-12 for x in XS)
ALT = ("Axes with x from -1 to 1. An increasing S-shaped graph passes through the origin and rises without bound "
       "near the dashed vertical line x = 1 and falls without bound near the dashed line x = -1.")


@figure("n3-mcont-line-homeomorphism", size=(FULL * 0.7, 2.3), alt=ALT)
def line(c):
    c.view(-2.4, 2.4, -3.4, 3.6)
    c.axes(-1.6, 1.6, -3.2, 3.2, xticks=(-1, 1), yticks=(-2, 2), xticklabels=("", ""), zero="", over=0.15)
    c.label((-1, -0.05), "-1", pos="below left", size="footnotesize", gap=2)
    c.label((1, -0.05), "1", pos="below right", size="footnotesize", gap=2)
    c.segment((1, -3.2), (1, 3.2), color="muted", width=0.5, dash="dashed")
    c.segment((-1, -3.2), (-1, 3.2), color="muted", width=0.5, dash="dashed")
    c.function(h, -0.76, 0.76, n=300, color="accent")
    c.label((1.05, 2.3), r"h(x) = \frac{x}{1 - |x|}", pos="right", size="footnotesize", color="accent")
