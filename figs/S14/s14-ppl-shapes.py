"""S14, Chapter 5, fig:ppl-shapes. Bao's shape A = (0, 0), B = (4, 2), C = (3, 4), D = (-1, 2): the long sides have
the slope 1/2 and the short sides have the slope -2, so each corner is a right angle."""

from fractions import Fraction

from mhb.figlib import FILL, FULL, figure, tint
from _s14 import LINE, dot, plane

CORNERS = {"A": (0, 0), "B": (4, 2), "C": (3, 4), "D": (-1, 2)}
POS = {"A": "below right", "B": "right", "C": "above", "D": "left"}
BOX = (-2, 5, -1, 5)


def slope(p, q):
    return Fraction(q[1] - p[1], q[0] - p[0])


@figure("s14-ppl-shapes", size=(FULL * 0.55, 2.8), alt="A coordinate plane from -2 to 5 across and -1 to 5 up. A shaded four-sided shape has the corners A = (0, 0), B = (4, 2), C = (3, 4) and D = (-1, 2). The long sides AB and DC rise gently, the short sides BC and AD are steep, and a square mark shows a right angle at each corner.")
def shapes(c):
    P = plane(c, *BOX, ux=0.45, uy=0.45)
    names = list(CORNERS)
    pts = [CORNERS[n] for n in names]
    c.polygon([P(p) for p in pts], fill=tint("accent", 0.82), color=None, layer=FILL)
    c.path([P(p) for p in pts], color="accent", width=LINE, closed=True)
    for i, n in enumerate(names):
        v, a, b = pts[i], pts[(i + 1) % 4], pts[i - 1]
        assert slope(v, a) * slope(v, b) == -1
        c.right_angle(P(v), P(a), P(b))
        dot(c, P, v, label=f"{n} = ({v[0]}, {v[1]})", pos=POS[n], size="scriptsize")
    c.label(P((2, 1)), "\\tfrac{1}{2}", pos="below right", size="scriptsize", gap=2)
    c.label(P((Fraction(7, 2), 3)), "-2", pos="right", size="scriptsize", gap=2)
