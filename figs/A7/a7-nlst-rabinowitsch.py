"""A7, Chapter 6, fig:nlst-rabinowitsch. The surface tf = 1 for f = x over the plane with coordinates x and y.

Oblique view: x to the right, y into the page, t up. The surface is drawn by the curves t = 1/x for fixed y and by its
straight lines for fixed x. The program checks every drawn point against tx = 1, and that no t solves t 0 = 1.
"""

from mhb.figlib import WIDE, figure, tint


def view(x, y, t):
    return (x + 0.2 * y, 0.5 * t + 0.32 * y)


XS = [0.45 + 1.75 * (k / 40) ** 1.6 for k in range(41)]
YS = (-1.0, 0.0, 1.0)
CURVES = [[(s * x, y, 1 / (s * x)) for x in XS] for s in (1, -1) for y in YS]
RULES = [[(s * x, y, 1 / (s * x)) for y in (-1.0, 1.0)] for s in (1, -1) for x in (0.45, 0.6, 0.85, 1.3, 2.2)]
for p in [q for c in CURVES + RULES for q in c]:
    assert abs(p[2] * p[0] - 1) < 1e-12
assert all(t * 0 != 1 for t in range(-50, 51))

ALT = ("An oblique view of the plane with coordinates x and y, shaded, with the line x = 0 drawn heavy across it. Above the "
       "right half a curved surface rises steeply toward that line. Below the left half another sheet falls steeply "
       "toward it. A dashed vertical segment joins the point of the plane with x = 1 to the surface above it, and "
       "another joins the point with x = -1 to the surface below it.")

COL = "accent"
Y = 1.6   # half the depth of the drawn part of the plane


@figure("a7-nlst-rabinowitsch", size=(WIDE * 0.8, 2.7), alt=ALT)
def trick(c):
    c.polygon([view(-2.4, -Y, 0), view(2.4, -Y, 0), view(2.4, Y, 0), view(-2.4, Y, 0)], fill=tint(COL, 0.88),
              color="muted", width=0.4)
    c.segment(view(0, -Y, 0), view(0, Y, 0), color="ink", width=1.2)
    c.label(view(-0.15, Y, 0), "f = 0", pos="above left", size="footnotesize")
    for r in RULES:
        c.segment(view(*r[0]), view(*r[1]), color=COL, width=0.4)
    for line in CURVES:
        c.curve([view(*p) for p in line], color=COL, width=0.9)
    for s in (1, -1):
        c.segment(view(s, 0, 0), view(s, 0, s), color="ink", width=0.6, dash="dashed")
        c.point(view(s, 0, 0), color="ink", hollow=True)
        c.point(view(s, 0, s), color="ink")
    c.label(view(2.2, 1, 1 / 2.2), "tf = 1", pos="above", size="footnotesize")
    c.label(view(2.4, 0, 0), r"k^2", pos="below right", size="footnotesize")
    o = view(-2.9, 0, 0)
    c.arrow(o, (o[0], o[1] + 0.8), color="muted", width=0.5)
    c.label((o[0], o[1] + 0.8), "t", pos="above", size="footnotesize", color="muted")
