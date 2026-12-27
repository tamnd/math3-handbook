"""S19, Chapter 6, fig:rad-wrap (03-rad-real.md).

The number line is the vertical line x = 1, with 0 at the point (1, 0). Wrapping it round the unit circle takes the
number t to the point P(t) at the arc distance t from (1, 0): counterclockwise for t > 0, clockwise for t < 0.
"""
import math

from mhb.figlib import figure

from uci_draw import P


def Pt(t):
    return P(math.degrees(t))


for t in (1, 2, 3, -1):
    x, y = Pt(t)
    assert abs(x * x + y * y - 1) < 1e-12
assert math.pi > 3 and Pt(3)[1] > 0          # the point of 3 is still above the x-axis, just before pi


@figure("s19-rad-wrap", size=(3.0, 2.9), alt="The unit circle and the vertical line x = 1, which touches it at (1, 0). The line carries the numbers -1, 0, 1, 2 and 3. The part of the line from -1 to 1 is thick, and so is the arc from P(-1) to P(1) on which it lands when the line is wrapped round the circle. The number 1 goes to the point P(1) in the first quadrant, 2 to P(2) in the second quadrant, 3 to P(3) close to (-1, 0), and -1 to P(-1) in the fourth quadrant.")
def wrap(k):
    k.axes(-1.3, 1.5, -1.4, 3.2, xticks=(), yticks=(), zero="")
    k.circle((0, 0), 1.0, color="muted")
    k.segment((1, -1.3), (1, 3.2), color="ink")
    for t in (-1, 0, 1, 2, 3):
        k.tick((1, t), (1, 0))
        k.label((1, t), str(t), pos="above right" if t == 0 else "right", size="footnotesize")
    for t, pos in ((1, None), (2, "above left"), (3, "left"), (-1, None)):
        if pos:
            k.point(Pt(t), f"P({t})", pos=pos, color="accent")
        else:
            # P(1) and P(-1): the label goes inside the circle, clear to the right of the y-axis
            k.point(Pt(t), color="accent")
            dx, side = (0.08, "below left") if t == 1 else (0.17, "above left")
            k.label((Pt(t)[0] + dx, Pt(t)[1]), f"P({t})", pos=side, color="accent")
    k.point((1, 0), color="accent")
    n = 30
    k.curve([Pt(1.0 * i / n) for i in range(n + 1)], color="accent", width=1.6)
    k.curve([Pt(-1.0 * i / n) for i in range(n + 1)], color="accent", width=1.6)
    k.segment((1, -1), (1, 1), color="accent", width=1.6)
