"""N15, Chapter 4, fig:plsh-glue. The glued function max(v_1, v_2) on an interval.

The program checks that v_1 < v_2 at the ends of the interval, and that v_1 > v_2 exactly between the two roots.
"""

import numpy as np

from mhb.figlib import WIDE, figure

E = 0.8


def v1(x):
    return x / 5 - 3 / 5


def v2(x):
    return x ** 2 - 1


LO, HI = 0.1 - np.sqrt(0.41), 0.1 + np.sqrt(0.41)
assert np.isclose(v1(LO), v2(LO)) and np.isclose(v1(HI), v2(HI)) and -E < LO < HI < E
X = np.linspace(-E, E, 401)
assert np.array_equal(v1(X) > v2(X), (X > LO) & (X < HI))
# on the circle |z| = 4/5 the function v_1 is at most 4/25 - 3/5 = -0.44 and v_2 is -0.36
assert v1(E) < v2(E) and np.isclose(v1(E), -0.44) and np.isclose(v2(E), -0.36)

ALT = ("A chart over the interval from -1.4 to 1.4. A parabola has its lowest point (0, -1). A thin straight segment "
       "with hollow ends lies over the interval from -4/5 to 4/5 and rises slowly. It is above the parabola in the "
       "middle and below it at both ends. A thick line follows the parabola outside, and the segment in the middle.")


@figure("n15-plsh-glue", size=(WIDE, 2.4), alt=ALT)
def glue(c):
    c.view(-1.75, 1.85, -1.2, 1.12)
    c.axes(-1.5, 1.5, -1.05, 0.9, xlabel=r"\operatorname{Re} z", ylabel="", xticks=(), yticks=(), zero="", over=0.08)
    for x, s in ((-E, r"-\frac45"), (E, r"\frac45")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), s, pos="above", size="footnotesize")
        c.path([(x, 0), (x, v2(x))], color="muted", width=0.5, dash="dashed")
    left, mid, right = np.linspace(-1.37, LO, 60), np.linspace(LO, HI, 60), np.linspace(HI, 1.37, 60)
    c.path(np.column_stack([mid, v2(mid)]), color="ink", width=0.7)
    c.path([(-E, v1(-E)), (E, v1(E))], color="ink", width=0.7)
    line = np.concatenate([np.column_stack([left, v2(left)]), np.column_stack([mid, v1(mid)]),
                           np.column_stack([right, v2(right)])])
    c.path(line, color="accent", width=2.0)
    for x in (-E, E):
        c.point((x, v1(x)), hollow=True, r=1.8)
    c.label((-1.2, v2(-1.2)), "v_2", pos="left")
    c.label((-E, v1(-E)), "v_1", pos="below left")
    c.label((0.35, v2(0.35)), "v_2", pos="below right")
