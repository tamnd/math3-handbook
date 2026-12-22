"""G7, Chapter 7, fig:bzt-move. The parabola y = x^2 and the lines y = x + c for c = 3/2, 1/2, -1/4, -1.

The common points have x^2 - x - c = 0 with the discriminant 1 + 4c. So c = -1/4 gives the tangent at (1/2, 1/4).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

LINES = [(1.5, r"\tfrac32"), (0.5, r"\tfrac12"), (-0.25, r"-\tfrac14"), (-1.0, "-1")]


def roots(c):
    d = 1 + 4 * c
    return sorted({(1 - d**0.5) / 2, (1 + d**0.5) / 2}) if d >= 0 else []


assert [len(roots(c)) for c, _ in LINES] == [2, 2, 1, 0] and roots(-0.25) == [0.5]

ALT = ("A parabola and four parallel lines that rise to the right. The upper two lines meet the parabola in two points "
       "each, the third touches it in one point, and the lowest line does not meet it.")


@figure("g7-bzt-move", size=(FULL * 0.62, 2.5), alt=ALT)
def move(cv):
    cv.view(-2.1, 3.4, -1.7, 4.0)
    x = np.linspace(-1.95, 1.95, 79)
    cv.path(np.column_stack([x, x * x]), color="accent", width=style.CURVE)
    for c, name in LINES:
        tangent = len(roots(c)) == 1
        a, b = max(-1.7, -1.6 - c), 2.25
        cv.segment((a, a + c), (b, b + c), color="ink" if tangent else "muted", width=style.VECTOR if tangent else 0.6)
        cv.label((b, b + c), f"c = {name}", pos="right", size="footnotesize", gap=3)
        for r in roots(c):
            assert abs(r * r - r - c) < 1e-12
            cv.point((r, r * r), color="ink")
