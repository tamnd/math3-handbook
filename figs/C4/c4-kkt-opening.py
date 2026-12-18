"""C4, Chapter 3, fig:kkt-opening. The disc x^2 + y^2 <= 5 cut by the line y = 1, with the level lines of f = -x - 2y.

The region is the disc of radius sqrt(5) below the chord from (-2, 1) to (2, 1). The level lines x + 2y = c are drawn
for c = 0, 2, 4 and 5. The program checks that the corner (2, 1) lies on both boundaries, that x + 2y is at most 4 on
a fine sample of the boundary with equality only at the corner, and that the line c = 5 touches the circle at (1, 2),
a point with y > 1 that the cut removes."""

import math

from mhb.figlib import WIDE, figure

R = math.sqrt(5)
A0 = math.degrees(math.asin(1 / R))          # the angle of the corner (2, 1)
N = 400
SWEEP = 180 + 2 * A0                         # clockwise from the angle A0 to the angle 180 - A0
ARC = [(R * math.cos(math.radians(A0 - t)), R * math.sin(math.radians(A0 - t)))
       for t in [k * SWEEP / N for k in range(N + 1)]]
REGION = ARC                                  # from (2, 1) clockwise down to (-2, 1); the chord closes it
assert abs(ARC[0][0] - 2) < 1e-12 and abs(ARC[0][1] - 1) < 1e-12
assert abs(ARC[-1][0] + 2) < 1e-12 and abs(ARC[-1][1] - 1) < 1e-12
assert all(y <= 1 + 1e-12 for _, y in ARC)
BOUNDARY = ARC + [(-2 + 4 * k / N, 1.0) for k in range(N + 1)]
VALUES = [x + 2 * y for x, y in BOUNDARY]
assert abs(max(VALUES) - 4) < 1e-12
assert all(v < 4 - 1e-6 for (x, y), v in zip(BOUNDARY, VALUES) if math.hypot(x - 2, y - 1) > 1e-3)
assert 1 ** 2 + 2 ** 2 == 5 and 1 + 2 * 2 == 5 and 2 > 1
LEVELS = (0, 2, 4, 5)
X0, X1, Y0, Y1 = -3.0, 3.4, -2.8, 3.0

ALT = ("A tinted region: a disc with its top cut off by a horizontal line. Four parallel lines fall from upper left "
       "to lower right, the level lines of the objective. The line marked 4 touches the region only at its right "
       "corner (2, 1), marked in the accent colour. The line marked 5 touches the full circle at the point (1, 2), "
       "drawn hollow, above the cut.")


def ends(cv):
    """The part of the line x + 2y = c inside the window."""
    pts = []
    for x in (X0, X1):
        y = (cv - x) / 2
        if Y0 <= y <= Y1:
            pts.append((x, y))
    for y in (Y0, Y1):
        x = cv - 2 * y
        if X0 < x < X1:
            pts.append((x, y))
    pts.sort()
    return pts[0], pts[-1]


@figure("c4-kkt-opening", size=(WIDE, 2.9), alt=ALT)
def opening(c):
    c.view(X0, X1, Y0, Y1)
    c.axes(-2.7, 2.9, -2.6, 2.6, xlabel="x", ylabel="y", xticks=[-2, 2], yticks=[-2, 1, 2])
    c.region(REGION, color="accent", edge="ink")
    c.arc((0, 0), R, A0, 180 - A0, color="muted", width=0.5, dash="dashed")
    for cv in LEVELS:
        p, q = ends(cv)
        c.segment(p, q, color="ink" if cv == 4 else "muted", width=0.8 if cv == 4 else 0.5)
        c.label(q, f"c = {cv}", pos="left", size="footnotesize")
    c.point((2, 1), label="(2, 1)", pos="below right", color="accent")
    c.point((1, 2), label="(1, 2)", pos="above left", hollow=True)
