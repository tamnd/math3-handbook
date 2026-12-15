"""S10, Chapter 11, fig:quad-quadrants. The four quadrants, numbered I to IV against the turn of a clock from the
top right, with the signs of the coordinates in each. A(-3, 2) is in II, B(2, -1) is in IV, and C(3, 0) is on the
x-axis, in no quadrant."""

from mhb.figlib import FULL, figure, tint
from _s10 import plane

QUAD = [("I", 1, 1), ("II", -1, 1), ("III", -1, -1), ("IV", 1, -1)]
POINTS = [((-3, 2), "A", "below"), ((2, -1), "B", "below right")]


def sign(v):
    return "+" if v > 0 else "-"


@figure("s10-quad-quadrants", size=(FULL * 0.62, 3.2), alt="A coordinate plane from -4 to 4 in both directions. The four parts are shaded in two light tints and named I at the top right with signs plus plus, II at the top left with minus plus, III at the bottom left with minus minus, and IV at the bottom right with plus minus. The point A at (-3, 2) is in II, B at (2, -1) is in IV, and the hollow point C at (3, 0) is on the x-axis.")
def quadrants(c):
    U = 0.45
    for name, sx, sy in QUAD:
        k = 0.88 if sx * sy > 0 else 0.94
        box = [(0, 0), (4 * sx * U, 0), (4 * sx * U, 4 * sy * U), (0, 4 * sy * U)]
        c.polygon(box, fill=tint("accent", k), color=None)
    P = plane(c, -4, 4, -4, 4, unit=U)
    for name, sx, sy in QUAD:
        c.label(P((2.2 * sx, 3.1 * sy)), rf"\mathrm{{{name}}}\ ({sign(sx)}, {sign(sy)})", pos="center", size="small")
    for (a, b), name, pos in POINTS:
        assert a != 0 and b != 0
        c.point(P((a, b)), color="accent", r=2.6)
        c.label(P((a, b)), f"{name}({a}, {b})", pos=pos, size="footnotesize", gap=3)
    c.point(P((3, 0)), color="accent", r=2.6, hollow=True)
    c.label(P((3, 0)), "C(3, 0)", pos="above", size="footnotesize", gap=3)
