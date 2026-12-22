"""N11, Chapter 1, fig:esb-lipschitz. A corner that is a graph over a turned axis, a cusp and a slit.

(a) The square corner in axes turned by 45 degrees: the boundary is y2 = |y1|. The program checks the Lipschitz constant 1.
(b) 0 < y < x^2 is drawn for 0 < y < x^5, because the true cusp is too thin to see. The program checks that lines with a
slope leave the set at once: the length of the chord through (x, 0) in a direction with the slope m is about x^2/m.
(c) The disc without the segment from the center to (1, 0).
"""

import math

from mhb.figlib import FULL, figure

S = math.sqrt(0.5)


def turn(y1, y2):
    """The point with the coordinates y1, y2 in the axes turned by 45 degrees, e2' = (1, 1)/sqrt 2."""
    return (S * (y1 + y2), S * (-y1 + y2))


for t in (0.3, 0.9):
    assert math.dist(turn(t, t), (2 * S * t, 0)) < 1e-12 and math.dist(turn(-t, t), (0, 2 * S * t)) < 1e-12
for x in (0.2, 0.05, 0.01):
    # the chord from (x, 0) up with the slope 1 meets y = z^2 with z - x = z^2
    z = (1 - math.sqrt(1 - 4 * x)) / 2
    assert abs((z - x) - z * z) < 1e-12 and z - x < 3 * x * x

ALT = ("Three panels. (a) A square with a circle around its lower left corner. Two turned axes start at the corner: one "
       "runs along the diagonal into the square, the other is perpendicular to it. (b) A thin horn between the horizontal "
       "axis and a parabola, with its tip at the origin. Short vertical and slanted arrows from the axis leave the horn "
       "after a short way, the shorter the closer they are to the tip. (c) A shaded disc with a cut from the center to the "
       "right. Arrows point to the cut from both sides.")


@figure("n11-esb-lipschitz", size=(FULL * 0.95, 1.8), panels=3, share=False, aspect="equal", alt=ALT)
def draw(one, two, three):
    one.view(-0.75, 1.65, -0.75, 1.65)
    one.polygon([(0, 0), (1.5, 0), (1.5, 1.5), (0, 1.5)], fill="accent!15", color="ink", width=1.3)
    one.circle((0, 0), 0.62, color="muted", width=0.7, dash="dashed")
    one.arrow((0, 0), turn(0, 1.35), color="accent", width=0.9)
    one.arrow(turn(-0.85, 0), turn(0.85, 0), color="accent", width=0.9)
    one.label(turn(0, 1.35), "y_2", pos="above right", color="accent", size="footnotesize", gap=2)
    one.label(turn(0.85, 0), "y_1", pos="right", color="accent", size="footnotesize", gap=2)
    one.label((-0.44, -0.44), "B", pos="below left", size="footnotesize", gap=2)
    one.label((1.12, 0.3), "U", pos="center")
    two.view(-0.35, 1.65, -0.75, 1.25)
    top = [(1.1 * i / 60, (1.1 * i / 60) ** 2) for i in range(61)]
    two.polygon(top + [(1.1, 0)], fill="accent!15", color="accent!15", width=0.2)
    two.path(top, color="ink", width=1.3)
    two.segment((0, 0), (1.1, 0), color="ink", width=1.3)
    for x in (0.3, 0.55, 0.8):
        two.arrow((x, 0), (x, x * x + 0.18), color="muted", width=0.6)
        two.arrow((x, 0), (x + 0.7 * (x * x + 0.2), x * x + 0.2), color="muted", width=0.6)
    two.point((0, 0), color="ink", r=1.6)
    two.label((0, 0), "0", pos="below left", size="footnotesize", gap=2)
    two.label((0.75, 0), "U", pos="below", gap=3)
    three.view(-1.2, 1.2, -1.2, 1.2)
    three.polygon([(math.cos(2 * math.pi * i / 180), math.sin(2 * math.pi * i / 180)) for i in range(181)],
                  fill="accent!15", color="ink", width=1.3)
    three.segment((0, 0), (1, 0), color="ink", width=1.6)
    for x in (0.35, 0.7):
        three.arrow((x, 0.42), (x, 0.06), color="muted", width=0.6)
        three.arrow((x, -0.42), (x, -0.06), color="muted", width=0.6)
    three.label((-0.5, 0.1), "U", pos="center")
