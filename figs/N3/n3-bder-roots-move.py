"""N3, Chapter 11, fig:bder-roots-move.

The real roots of p_c(x) = x^3 - 3x + c for c in [-3, 3]. A point (c, x) is on the curve when c = 3x - x^3. For
|c| < 2 there are three simple roots, and each moves smoothly with c, with dx/dc = -1/p_c'(x) = 1/(3 - 3x^2). At
c = 2 the roots 1 and 1 merge, since p_2(x) = (x - 1)^2 (x + 2), and at c = -2 the roots -1 and -1 merge. There
p_c'(x) = 0, and the implicit function theorem does not apply. The three roots at c = 1 are 1.532, 0.347 and -1.879.

The method: the program draws the curve c = 3x - x^3 for x in [-2.1, 2.1], and checks the roots at c = 1 by
Newton's method.
"""

from mhb.figlib import FULL, figure


def root(c, x):
    for _ in range(60):
        x -= (x ** 3 - 3 * x + c) / (3 * x * x - 3)
    return x


R1 = sorted(root(1, x0) for x0 in (2, 0, -2))
assert [round(r, 3) for r in R1] == [-1.879, 0.347, 1.532]
X = [-2.1 + 4.2 * i / 400 for i in range(401)]
ALT = ("Axes with the coefficient c from -3 to 3 across and the roots x from -2 to 2 up. An S-shaped curve lies on "
       "its side: for c between -2 and 2 a vertical line meets it three times. At c = 2 and c = -2 the curve turns "
       "back, with vertical tangents, where two roots meet. A dashed vertical line at c = 1 meets the curve at "
       "three marked roots.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-bder-roots-move", size=(FULL * 0.6, 2.2), aspect="auto", alt=ALT)
def roots(c):
    c.view(-3.4, 3.7, -2.5, 2.6)
    halo_axes(c, -3.1, 3.1, -2.25, 2.25, xlabel="c", ylabel="x", xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], over=0.15)
    c.curve([(3 * x - x ** 3, x) for x in X if abs(3 * x - x ** 3) <= 3.1], color="accent", width=1.1)
    c.segment((1, -2.25), (1, 2.25), color="muted", width=0.5, dash="dashed")
    for r in R1:
        c.point((1, r), color="ink", r=1.4)
    c.point((2, 1), color="ink", hollow=True, r=1.6)
    c.point((-2, -1), color="ink", hollow=True, r=1.6)
    c.label((2, 1), r"c = 2", pos="right", size="scriptsize")
    c.label((-2, -1), r"c = -2", pos="left", size="scriptsize")
