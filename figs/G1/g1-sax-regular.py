"""G1, Chapter 6, fig:sax-regular. Regularity in the form with closed neighbourhoods (prop:sax-regular-nbhd).

The space is the box BOX of the plane. F is a closed ellipse, W an open ellipse round it, and V an open disc round
the point x. Panel (a) shows V and W. Panel (b) shades U = X minus F and draws the closed disc, the closure of V.
The program checks on a grid that F lies in W, that the closed disc misses W (so V lies in X minus W, a closed set),
and that the closed disc misses F (so the closure of V lies in U).
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

BOX = (-1.6, -1.05, 1.6, 1.05)
X0, RV = (-0.75, 0.05), 0.48
F = ((0.62, -0.05), (0.42, 0.6))
W = ((0.62, -0.05), (0.7, 0.88))


def inside(e, p, strict=True):
    (cx, cy), (a, b) = e
    v = ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2
    return v < 1 if strict else v <= 1


GRID = [(x, y) for x in np.linspace(BOX[0], BOX[2], 161) for y in np.linspace(BOX[1], BOX[3], 106)]
assert all(inside(W, p) for p in GRID if inside(F, p, strict=False))
closed_v = [p for p in GRID if np.hypot(p[0] - X0[0], p[1] - X0[1]) <= RV]
assert closed_v and not any(inside(W, p) for p in closed_v)
assert not any(inside(F, p, strict=False) for p in closed_v)

ALT = ("Two boxes. Left: a point x in a dashed disc V, and a shaded closed set F in a dashed oval W; the disc and the "
       "oval do not meet. Right: the same picture, with the part of the box outside F shaded as U, and the disc V "
       "drawn with a solid edge for its closure, which lies inside U.")


def ellipse(e, n=120):
    (cx, cy), (a, b) = e
    return [(cx + a * np.cos(t), cy + b * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]


def rounded(x0, y0, x1, y1, r, n=7):
    """The corners of a rectangle with round corners of radius r, as the frame rounded_rect draws it."""
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for t in np.radians(np.linspace(a0, a0 + 90, n)):
            pts.append((cx + r * np.cos(t), cy + r * np.sin(t)))
    return pts


def common(c):
    c.view(BOX[0] - 0.05, BOX[2] + 0.05, BOX[1] - 0.05, BOX[3] + 0.05)
    c.polygon(ellipse(F), fill=tint("accent", 0.6), color="accent", width=0.6)
    c.label(F[0], "F", pos="center", size="footnotesize", color="accent")
    c.path(ellipse(W), color="ink", width=0.7, dash="dashed", closed=True)
    c.label((W[0][0] + 0.56, W[0][1] + 0.8), "W", pos="center", size="scriptsize")
    c.point(X0, "x", pos="above", r=1.5)


@figure("g1-sax-regular", size=(FULL * 0.8, 1.9), panels=2, alt=ALT)
def regular(a, b):
    common(a)
    a.rounded_rect(*BOX, r=0.15, color="muted", width=0.6)
    a.circle(X0, RV, color="ink", width=0.7, dash="dashed")
    a.label((X0[0], X0[1] - RV), "V", pos="below", size="scriptsize", gap=2)
    b.rounded_rect(*BOX, r=0.15, color="muted", width=0.6)
    b.region(rounded(*BOX, 0.15), color="muted", k=0.75)
    common(b)
    b.circle(X0, RV, color="ink", width=0.9)
    b.label((X0[0], X0[1] - RV), r"\overline{V}", pos="below", size="scriptsize", gap=2)
    b.label((BOX[0] + 0.22, BOX[3] - 0.22), "U", pos="center", size="footnotesize")
