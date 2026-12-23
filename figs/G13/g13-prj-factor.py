"""G13, Chapter 7, fig:prj-factor. A closed subscheme X of a projective space over S, with the projection f and one fibre."""

from mhb.figlib import FULL, figure, tint

W, Y0, Y1 = 7.0, 1.3, 4.3
SX = 3.4
curve = lambda t: (W / 2 + 3.6 * t * (t * t - 0.72) / 0.75 + 0.9 * t, (Y0 + Y1) / 2 + 1.5 * t)
T = [-1 + i / 200 for i in range(401)]
PTS = [p for p in map(curve, T) if 0 <= p[0] <= W]
# the parameters where the curve crosses the fibre over s
CROSS = [curve((a + b) / 2) for a, b in zip(T, T[1:]) if (curve(a)[0] - SX) * (curve(b)[0] - SX) < 0]
assert len(CROSS) == 3

ALT = ("A rectangle, the projective space over S, stands above a horizontal line S. A curve X with a double bend lies in the rectangle. "
       "A dashed vertical line over the point s of S meets X in marked points. An arrow f points from X down to S.")


@figure("g13-prj-factor", size=(FULL, 2.7), alt=ALT)
def factor(c):
    c.path([(0, Y0), (W, Y0), (W, Y1), (0, Y1)], closed=True, fill=tint("accent", 0.92), color="muted", width=0.8, layer=0)
    c.curve(PTS, color="accent", width=1.6)
    c.segment((SX, Y0), (SX, Y1), color="ink", width=0.8, dash="dashed")
    for p in CROSS:
        c.point(p, color="ink", r=2.4)
    c.segment((0, 0), (W, 0), color="ink", width=1.0)
    c.point((SX, 0), color="ink", r=2.4)
    c.label((SX, 0), "s", pos="below", gap=6)
    c.label((W, 0), "S", pos="right", gap=6)
    c.label((W, (Y0 + Y1) / 2), "\\mathbb{P}^n_S", pos="right", gap=6)
    c.label((SX, Y1), "\\mathbb{P}^n_{\\kappa(s)}", pos="above", gap=5)
    c.label(curve(-0.44), "X", pos="right", gap=8, color="accent")
    x, y = curve(-0.56)   # f starts at the curve X, a little below the lower bend
    c.arrow((x, y - 0.08), (x, 0.2), color="ink", width=0.9)
    c.label((x, Y0 / 2), "f", pos="right", gap=5)
