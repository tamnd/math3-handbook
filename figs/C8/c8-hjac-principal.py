"""C8, Chapter 9, fig:hjac-principal. The motions of the oscillator from q = 1/2 meet again at t = pi.

q(t) = cos(t)/2 + p0 sin(t) for p0 = -2, -1.5, ..., 2. The program asserts that all of them are at -1/2 at t = pi, and
that between 0 and pi the end q(t) grows with p0.
"""

import math

import numpy as np

from mhb.figlib import figure, style

P0 = np.linspace(-2, 2, 9)


def q(p, t):
    return 0.5 * math.cos(t) + p * math.sin(t)


assert all(abs(q(p, math.pi) + 0.5) < 1e-12 for p in P0)
for t in np.linspace(0.01, 3.13, 50):
    assert np.all(np.diff([q(p, t) for p in P0]) > 0)

ALT = ("Nine curves over the time axis start at one point at height one half, spread out, and meet again at the time pi "
       "at height minus one half. After this point they spread out once more. Dashed vertical lines stand at the "
       "times 0 and pi.")


@figure("c8-hjac-principal", size=(4.5, 2.5), aspect="auto", alt=ALT)
def principal(c):
    c.axes(0, 4.7, -2.4, 2.4, xlabel="t", ylabel="q", xticks=(), yticks=(-2, -1, 1, 2),
           zero="0")
    for t in (0, math.pi):
        c.segment((t, -2.3), (t, 2.2), color="muted", width=style.CTRL, dash="dashed")
    for p in P0:
        c.path([(float(t), q(p, t)) for t in np.linspace(0, 4.4, 120)], color="accent", width=style.VECTOR)
    c.point((0, 0.5), color="ink", r=2.0)
    c.point((math.pi, -0.5), color="ink", r=2.0)
    c.label((math.pi, 2.2), r"t = \pi", pos="above", size="footnotesize")
