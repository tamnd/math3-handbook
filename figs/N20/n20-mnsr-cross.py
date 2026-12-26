"""N20, Chapter 11, fig:mnsr-cross. The set x1 x2 > 0 in the unit disc and two repairs of its corners.

The program checks the lengths 4 and 2 sqrt(2) of the boundaries in the disc, and that the first repair removes points
of the set and the second one adds points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

E1, E2 = np.array([1.0, 0]), np.array([0, 1.0])


def length(segments):
    return sum(np.linalg.norm(np.asarray(p) - q) for p, q in segments)


CROSS = [(-E1, E1), (-E2, E2)]
CUT = [(E1, E2), (-E1, -E2)]
FILL = [(-E1, E2), (E1, -E2)]
assert math.isclose(length(CROSS), 4)
assert math.isclose(length(CUT), 2 * math.sqrt(2)) and math.isclose(length(FILL), 2 * math.sqrt(2))
assert all(np.prod((p + q) / 2) > 0 for p, q in CUT) and all(np.prod((p + q) / 2) < 0 for p, q in FILL)


def arc(a, b):
    return [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in np.linspace(a, b, 31)]


ALT = ("Three discs of the same size. (a) A horizontal and a vertical line cross at the center. The upper right and "
       "the lower left quarter are shaded. (b) Only two caps are shaded, at the upper right and at the lower left. "
       "Each is cut off by a chord between the ends of the two lines. (c) A band from the lower left to the upper "
       "right is shaded, between two parallel chords. In (b) and (c) the old lines are dashed.")


@figure("n20-mnsr-cross", size=(FULL * 0.95, 1.9), panels=3, share=True, alt=ALT)
def draw(a, b, c):
    for s in (0, 180):
        a.region([(0, 0)] + arc(s, s + 90), color="accent", k=0.8)
        b.region(arc(s, s + 90), color="accent", k=0.8)
    c.region(arc(0, 90) + arc(180, 270), color="accent", k=0.8)
    for panel in (b, c):
        for p, q in CROSS:
            panel.segment(p, q, color="muted", width=0.5, dash="dashed")
    for panel, seg in ((a, CROSS), (b, CUT), (c, FILL)):
        panel.circle((0, 0), 1, color="muted", width=0.7)
        for p, q in seg:
            panel.segment(p, q, color="accent", width=1.5)
    a.point((0, 0), "0", pos="above left", gap=2)
    a.label((0.45, 0.45), "E", pos="center")
