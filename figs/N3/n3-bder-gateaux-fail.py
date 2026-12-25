"""N3, Chapter 11, fig:bder-gateaux-fail.

The function f(x, y) = x^3 y/(x^6 + y^2), f(0) = 0. (a) Level curves: on the curve y = s x^3 the value is s/(1 + s^2),
so the curves y = x^3 and y = -x^3 carry the values 1/2 and -1/2, and y = 2 x^3, y = x^3/2 carry 2/5. Each line through
0 meets these curves only at 0. (b) The values along the line y = x, t^2/(t^4 + 1), which tend to 0, and along the
curve y = x^3, where the value is 1/2. So all directional derivatives at 0 are 0, while f is not continuous at 0.

The method: the program checks the values s/(1 + s^2) on the curves at sample points.
"""

from mhb.figlib import FULL, figure


def f(x, y):
    return 0.0 if x == 0 and y == 0 else x ** 3 * y / (x ** 6 + y * y)


S = (1, -1, 2, 0.5, -2, -0.5)
COLS = ("series1", "series2", "series1", "series1", "series2", "series2")
DASH = ("solid", "solid", "dashed", "dotted", "dashed", "dotted")
for s in S:
    for x in (0.3, -0.7, 1.1):
        assert abs(f(x, s * x ** 3) - s / (1 + s * s)) < 1e-12
X = [-1.25 + 2.5 * i / 300 for i in range(301)]
T = [-1.5 + 3 * i / 300 for i in range(301)]
ALT = ("Two panels. Left: in the plane, six cubic curves y = s x cubed through the origin, on which the function is "
       "constant, with values one half on y = x cubed and minus one half on y = minus x cubed, and a dashed line y = "
       "x. Right: the values of the function along the line y = x, a curve with two humps that falls to 0 at 0 "
       "between them, and along the curve y = x cubed, the constant one half.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-bder-gateaux-fail", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def gateaux(a, b):
    a.view(-1.45, 1.55, -1.35, 1.45)
    halo_axes(a, -1.3, 1.3, -1.2, 1.2, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-1, 1], over=0.12)
    for s, col, d in zip(S, COLS, DASH):
        pts = [(x, s * x ** 3) for x in X if abs(s * x ** 3) <= 1.0]
        a.curve(pts, color=col, width=0.8, dash=d)
    a.segment((-1.0, -1.0), (1.0, 1.0), color="muted", width=0.5, dash="dashed")
    a.label((1.0, 1.0), r"f = \tfrac12", pos="above right", size="scriptsize", color="series1")
    a.label((-1.0, 1.0), r"f = -\tfrac12", pos="above left", size="scriptsize", color="series2")
    a.caption = r"curves $y = s x^3$ with $f = s/(1 + s^2)$"
    b.view(-1.75, 1.85, -0.12, 0.72)
    b.axes(-1.5, 1.5, 0, 0.6, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[0.5], yticklabels=[r"\tfrac12"],
           over=0.12)
    b.curve([(t, f(t, t)) for t in T], color="ink", width=0.9)
    b.curve([(t, 0.5) for t in T if abs(t) > 0.004], color="series1", width=0.9)
    b.point((0, 0), color="series1")
    b.label((1.3, f(1.3, 1.3)), r"f(t, t)", pos="below left", size="scriptsize")
    b.label((-1.2, 0.5), r"f(t, t^3)", pos="above", size="scriptsize", color="series1")
    b.caption = r"$f$ along $y = x$ and along $y = x^3$"
