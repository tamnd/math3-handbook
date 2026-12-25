"""P5, Chapter 1, fig:entr-simplex. Level lines of the entropy on the triangle of the laws with three letters.

On each ray from the centre the entropy decreases, since it is concave with its maximum in the centre. So a level is
crossed at most once on each ray, and bisection finds the place. The program checks the level 1 at the middle of the
edges, and that it touches them only there.
"""

import numpy as np

from mhb.figlib import FULL, figure

CORNERS = np.array([[0, 1], [-(3**0.5) / 2, -0.5], [3**0.5 / 2, -0.5]])   # the letters a, b, c
CENTRE = np.full(3, 1 / 3)
LEVELS = [0.5, 0.8, 1.0, 1.2, 1.4, 1.5]


def H(p):
    q = p[p > 1e-15]
    return float(-(q * np.log2(q)).sum())


def crossing(angle, level):
    """The point on the ray from the centre with this entropy, or None if the ray leaves the triangle before."""
    d = np.linalg.lstsq(np.vstack([CORNERS.T, np.ones(3)]), np.array([np.cos(angle), np.sin(angle), 0]), rcond=None)[0]
    end = min(-CENTRE[i] / d[i] for i in range(3) if d[i] < -1e-12)
    lo, hi = 0.0, end
    if H(np.maximum(CENTRE + end * d, 0)) > level + 1e-9:
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if H(np.maximum(CENTRE + mid * d, 0)) > level else (lo, mid)
    return np.maximum(CENTRE + hi * d, 0)


for angle in (-np.pi / 2, np.pi / 6, 5 * np.pi / 6):   # towards the middle of each edge
    p = crossing(angle, 1.0)
    assert np.allclose(np.sort(p), [0, 0.5, 0.5], atol=1e-6)
for t in np.linspace(0.01, 0.49, 49):
    assert H(np.array([t, 1 - t, 0])) < 1
assert np.isclose(H(CENTRE), np.log2(3)) and np.isclose(np.log2(3), 1.585, atol=5e-4)

ALT = ("A triangle with the letters a, b and c at its corners. Closed curves with the levels 1.5, 1.4, 1.2 and 1 lie "
       "around a dot in the centre, and the curve of the level 1 touches each edge at its middle. The levels 0.8 and "
       "0.5 are three short arcs each, one around each corner.")


@figure("p5-entr-simplex", size=(0.75 * FULL, 3.3), alt=ALT)
def simplex(c):
    c.polygon([tuple(p) for p in CORNERS], color="ink", width=0.8)
    turn = np.linspace(np.pi / 2, np.pi / 2 + 2 * np.pi, 361)
    for level in LEVELS:
        run = []
        for angle in [*turn, None]:
            p = None if angle is None else crossing(angle, level)
            x, y = (0, 0) if p is None else p @ CORNERS
            if p is not None and (level == 0.5 or y < 0 or abs(x) > 0.05):   # a gap for the number
                run.append((x, y))
            elif run:
                if level == 0.5 and run[-1][1] > 0:   # the arc is too short for a gap: its number is outside
                    c.label((-run[-1][0], run[-1][1]), "0.5", pos="right", size="footnotesize", gap=3)
                c.curve(run, width=1.4 if level == 1 else 0.8)
                run = []
        if level > 0.5:
            c.label(tuple(crossing(np.pi / 2, level) @ CORNERS), f"{level:g}", pos="center", size="footnotesize")
    c.point((0, 0))
    for i, (letter, pos) in enumerate((("a", "above"), ("b", "below left"), ("c", "below right"))):
        c.label(tuple(CORNERS[i]), letter, pos=pos)
