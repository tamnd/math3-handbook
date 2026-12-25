r"""G17, Chapter 10, fig:mcgs-curves.

The surface of genus 2, seen from above. The outline is an oval of Cassini, |z - c| |z + c| = k^2, with c < k. A hole is a lens of
two circular arcs. Curves on the upper side are solid, and the parts on the lower side are dashed.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

C, K = 1.75, 1.85
NECK = math.sqrt(K * K - C * C)
HOLE, HALF, RISE = 1.5, 0.42, 0.15      # the centre of a hole, its half width and its half height


def oval(t):
    r = math.sqrt(C * C * math.cos(2 * t) + math.sqrt(K**4 - (C * C * math.sin(2 * t)) ** 2))
    return (r * math.cos(t), r * math.sin(t))


OUTLINE = [oval(2 * math.pi * i / 360) for i in range(360)]
RIGHT = OUTLINE[0][0]
assert all(abs(math.dist(p, (C, 0)) * math.dist(p, (-C, 0)) - K * K) < 1e-9 for p in OUTLINE)


def bow(p, q, h, n=40):
    """The parabola from p to q with the height h to the left of the direction from p to q."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    left = np.array([-d[1], d[0]]) / math.hypot(*d)
    return [tuple(p + t * d + 4 * t * (1 - t) * h * left) for t in np.linspace(0, 1, n)]


def hole(c, x):
    lens = bow((x - HALF, 0), (x + HALF, 0), RISE) + bow((x + HALF, 0), (x - HALF, 0), RISE)
    c.path(lens, color="ink", width=0.9, closed=True, fill="white")


def around(c, p, q, h, color, name, at, pos):
    """A curve around the tube between two points of the outline."""
    c.path(bow(p, q, -h), color=color, width=1.3)
    c.path(bow(p, q, h), color=color, width=0.9, dash="dashed")
    c.label(at, name, pos=pos, color=color)


ALT = ("A closed surface with two holes, seen from above. The curve a1 runs around the left hole and a2 around the right one. The curves "
       "b1 and b2 go around the tube between a hole and the outer edge, on the left and on the right. The curve c1 goes around the "
       "part between the holes. The curve s goes around the narrow middle part from top to bottom.")


@figure("g17-mcgs-curves", size=(4.9, 2.2), alt=ALT)
def curves(c):
    c.view(-RIGHT - 0.3, RIGHT + 0.3, -1.35, 1.35)
    c.path(OUTLINE, color="ink", width=1.0, closed=True, fill=tint("ink", 0.92))
    for x in (-HOLE, HOLE):
        hole(c, x)
    t = np.linspace(0, 2 * math.pi, 120)
    for i, x in enumerate((-HOLE, HOLE)):
        c.path([(x + 0.72 * math.cos(u), 0.44 * math.sin(u)) for u in t], color="ink", width=1.1, closed=True)
        c.label((x, 0.44), f"a_{i + 1}", pos="above")
    around(c, (-RIGHT, 0), (-HOLE - HALF, 0), 0.13, "series1", "b_1", (-RIGHT, 0), "left")
    around(c, (HOLE + HALF, 0), (RIGHT, 0), 0.13, "series1", "b_2", (RIGHT, 0), "right")
    around(c, (-HOLE + HALF, 0), (HOLE - HALF, 0), 0.13, "series1", "c_1", (0.42, -0.13), "below")
    around(c, (0, NECK), (0, -NECK), 0.14, "series2", "s", (0, NECK), "above")
