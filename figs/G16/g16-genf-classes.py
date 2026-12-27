"""G16, Chapter 12, fig:genf-classes. The sets E < b for E(u, x) = cos 2 pi u - x^2 on the cylinder.

The program draws u from -.35 to .65, so that the maximum u = 0 and the saddle u = 1/2 are inside. It asserts the two
critical points with their values and the signs of the second derivatives, and it counts the parts of the set and of
its complement on a grid of the cylinder.
"""

import math

import numpy as np

from mhb.figlib import figure, style

TAU = 2 * math.pi
U0, U1, R = -0.35, 0.65, 2.0
LEVELS = (-1.5, -0.2, 1.3)


def e(u, x):
    return np.cos(TAU * u) - x**2


def parts(mask):
    """The number of parts of a set of cells of the cylinder; the first index is periodic."""
    n, m = mask.shape
    seen, count = np.zeros_like(mask), 0
    for s in np.argwhere(mask):
        s = tuple(s)
        if seen[s]:
            continue
        count, stack = count + 1, [s]
        seen[s] = True
        while stack:
            i, j = stack.pop()
            for t in (((i + 1) % n, j), ((i - 1) % n, j), (i, j + 1), (i, j - 1)):
                if 0 <= t[1] < m and mask[t] and not seen[t]:
                    seen[t] = True
                    stack.append(t)
    return count


G = e(np.arange(100)[:, None] / 100, np.linspace(-R, R, 101)[None, :])
assert [parts(G < b) for b in LEVELS] == [2, 1, 1] and [parts(G >= b) for b in LEVELS] == [1, 1, 0]
assert math.isclose(e(0.5, 0), -1) and math.isclose(e(0, 0), 1)
assert -math.cos(TAU * 0.5) * TAU**2 > 0 > -math.cos(0) * TAU**2
assert LEVELS[0] < -1 < LEVELS[1] < 1 < LEVELS[2]

ALT = (
    "Three pictures of a cylinder, cut open into a rectangle with black left and right sides. A hollow dot on the "
    "left marks the maximum, and a solid dot on the right marks the saddle. (a) Two blue regions, one at the top "
    "and one at the bottom, with a white band between them that is wide at the hollow dot and narrow at the solid "
    "dot. (b) Everything is blue but a white oval around the hollow dot. (c) The whole rectangle is blue."
)


@figure("g16-genf-classes", size=(5.2, 2.1), panels=3, alt=ALT, aspect="auto")
def classes(*cs):
    for c, b in zip(cs, LEVELS):
        c.view(U0 - 0.05, U1 + 0.05, -R - 0.1, R + 0.1)
        c.region([(U0, -R), (U1, -R), (U1, R), (U0, R)], color="series1", k=0.72)
        us = np.linspace(U0, U1, 201)
        h2 = np.cos(TAU * us) - b
        if (h2 > 0).any():
            if (h2 <= 0).any():
                w = math.acos(b) / TAU
                us = np.linspace(-w, w, 201)
                h2 = np.maximum(np.cos(TAU * us) - b, 0)
            h = np.sqrt(h2)
            assert np.allclose(e(us, h), b, atol=1e-9)
            c.path([*zip(us, h), *zip(us[::-1], -h[::-1])], color=None, closed=True, fill="white")
            if b > -1:
                c.path([*zip(us, h), *zip(us[::-1], -h[::-1])], color="series1", width=1.2, closed=True)
            else:
                c.path(list(zip(us, h)), color="series1", width=1.2)
                c.path(list(zip(us, -h)), color="series1", width=1.2)
        for u in (U0, U1):
            c.segment((u, -R), (u, R), color="ink", width=style.VECTOR)
        c.point((0.5, 0), r=2.0)
        c.point((0, 0), r=2.0, hollow=True)
    cs[0].caption, cs[1].caption, cs[2].caption = "$b = -1.5$", "$b = -.2$", "$b = 1.3$"
