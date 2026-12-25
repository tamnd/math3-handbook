"""N20, Chapter 11, fig:mnsr-touching. Two boundaries that touch, and the difference of their functions.

The program checks that v - u is nonnegative and is 0 only at the point 0.
"""

import numpy as np

from mhb.figlib import FULL, figure


def u(x):
    return -0.28 * x * x + 0.04 * x ** 3


def v(x):
    return 0.2 * x * x + 0.04 * x ** 3


X = np.linspace(-1.2, 1.2, 121)
D = v(X) - u(X)
assert np.all(D >= 0) and np.count_nonzero(D < 1e-12) == 1 and abs(X[D.argmin()]) < 1e-12
ALT = ("(a) Two curves touch at a point x. The lower one bends down on both sides and the upper one bends up. The set "
       "E below the lower curve is shaded dark, and the set F below the upper curve has a light shade between the two "
       "curves. (b) The graph of the difference v - u over the same interval. It is a cup that is 0 at x and positive "
       "on both sides.")


@figure("n20-mnsr-touching", size=(FULL * 0.95, 2.0), panels=2, share=True, alt=ALT)
def draw(a, b):
    low = -0.95
    a.region([(x, v(x)) for x in X] + [(1.2, low), (-1.2, low)], color="accent", k=0.9)
    a.region([(x, u(x)) for x in X] + [(1.2, low), (-1.2, low)], color="accent", k=0.72)
    a.path([(x, v(x)) for x in X], color="ink", width=1.4)
    a.path([(x, u(x)) for x in X], color="accent", width=1.4)
    a.point((0, 0), "x", pos="above", gap=4)
    a.label((1.2, v(1.2)), r"\partial F", pos="right", color="ink", gap=3)
    a.label((1.2, u(1.2)), r"\partial E", pos="right", color="accent", gap=3)
    a.label((0, -0.55), "E", pos="center")
    b.segment((-1.3, 0), (1.3, 0), color="muted", width=0.7)
    b.path(np.stack([X, D], axis=1), color="accent", width=1.4)
    b.point((0, 0), "x", pos="below", gap=4)
    b.label((1.2, D[-1]), "v - u", pos="right", gap=3)
