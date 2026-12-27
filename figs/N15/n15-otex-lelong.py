"""N15, Chapter 12, fig:otex-lelong. The maximum over the ball of radius r against log r for three functions.

The program finds each maximum on a fine grid of (|z|, |w|) and compares it with the closed form in the picture.
"""

import numpy as np

from mhb.figlib import WIDE, figure

ANGLE = np.linspace(0, np.pi / 2, 4001)


def largest(f, r):
    # the maximum over the arguments is the sum of the absolute values of the terms, and it is on the sphere
    return np.log(np.max(f(r * np.cos(ANGLE), r * np.sin(ANGLE))))


X = np.linspace(-4.5, 1.2, 58)
ONE = np.array([largest(lambda z, w: z ** 2 + w ** 4, np.exp(v)) for v in X])
TWO = np.array([largest(lambda z, w: z ** 2 + w ** 3, np.exp(v)) for v in X])
THREE = np.array([largest(lambda z, w: z + 0.1, np.exp(v)) for v in X])
assert np.allclose(ONE, np.maximum(2 * X, 4 * X), atol=1e-6)
assert np.allclose(TWO, np.maximum(2 * X, 3 * X), atol=1e-6)
assert np.allclose(THREE, np.log(np.exp(X) + 0.1), atol=1e-6)
for v in (ONE, TWO, THREE):
    assert np.all(np.diff(v, 2) > -1e-7)
assert abs((THREE[1] - THREE[0]) / (X[1] - X[0])) < 0.15

ALT = ("A chart with log r across from -4.5 to 1.2. Two graphs are one straight line with the slope 2 up to the origin. "
       "Behind the origin they part: one has the slope 4 and the other the slope 3. A third curve is almost flat at the "
       "left end, a little above -2.3, and then goes up with a slope near 1.")


@figure("n15-otex-lelong", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def draw(a):
    a.view(-5.2, 3.1, -10.6, 5.9)
    a.axes(-4.7, 1.4, -9.4, 4.8, xlabel="", ylabel="", xticks=(-4, -3, -2, -1, 0, 1), yticks=(-8, -6, -4, -2, 0, 2, 4),
           over=0.3, origin=(-4.7, -9.4), zero="")
    a.label((1.7, -9.4), r"\log r", pos="right", gap=2)
    a.path([(-4.7, 0), (0, 0), (0, -9.4)], color="muted", width=0.4, dash="dotted")
    a.path(np.column_stack([X, ONE]), color="accent", width=1.5)
    a.path(np.column_stack([X, TWO]), color="ink", width=1.0, dash="dashed")
    a.path(np.column_stack([X, THREE]), color="ink", width=1.0)
    a.label((1.2, ONE[-1]), r"\lvert z \rvert^2 + \lvert w \rvert^4", pos="right", size="footnotesize", color="accent", gap=4)
    a.label((1.2, TWO[-1]), "z^2 - w^3", pos="right", size="footnotesize", gap=4)
    a.label((-3.4, THREE[11]), "z + 0.1", pos="above", size="footnotesize", gap=5)
