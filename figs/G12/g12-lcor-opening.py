"""G12, Chapter 4, fig:lcor-opening.

(a) A disc with a mark, turned by the multiples of 90 degrees from 0 to 720. (b) The unit quaternion over the turn.

The program checks with quaternions that cos(t/2) + sin(t/2) k turns the vector j by the angle t, and that it is -1 at 360
degrees and 1 at 720 degrees.
"""

import math

import numpy as np

from g12gexpkit import qmul
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

CONJ = np.array([1, -1, -1, -1])


def lift(deg):
    h = math.radians(deg) / 2
    return np.array([math.cos(h), 0, 0, math.sin(h)])


ANGLES = [90 * n for n in range(9)]
for d in ANGLES:
    q, t = lift(d), math.radians(d)
    image = qmul(qmul(q, np.array([0, 0, 1.0, 0])), q * CONJ)
    assert np.allclose(image, [0, -math.sin(t), math.cos(t), 0])
assert np.allclose(lift(360), [-1, 0, 0, 0]) and np.allclose(lift(720), [1, 0, 0, 0])
ALT = ("On the left nine discs in three rows, for the angles from 0 to 720 degrees in steps of 90. A mark on the disc turns "
       "and is up at 0, 360 and 720 degrees. On the right a circle with an arrow. It starts at 1, passes k at 180 degrees, "
       "-1 at 360 degrees and -k at 540 degrees, and is back at 1 at 720 degrees.")


@figure("g12-lcor-opening", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def opening(l, r):
    for n, d in enumerate(ANGLES):
        x, y, t = 2.9 * (n % 3), -2.85 * (n // 3), math.radians(90 + d)
        up = d % 360 == 0
        l.circle((x, y), 0.8, color="ink", width=0.8, fill=tint("accent" if up else "ink", 0.85 if up else 0.94))
        tip = (x + 0.8 * math.cos(t), y + 0.8 * math.sin(t))
        l.path([(x, y), tip], color="accent", width=1.4)
        l.point(tip, color="accent", r=2.0)
        l.label((x, y - 0.8), rf"{d}^\circ", pos="below", gap=3, size="footnotesize")
    r.path([(-1.5, 0), (1.75, 0)], color="muted", width=0.5, arrow="->")
    r.path([(0, -1.5), (0, 1.6)], color="muted", width=0.5, arrow="->")
    r.circle((0, 0), 1, color="accent", width=1.3)
    for a in (35, 125, 215, 305):
        p, u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]), math.radians(a + 90)
        r.path([p - 0.03 * np.array([math.cos(u), math.sin(u)]), p + 0.03 * np.array([math.cos(u), math.sin(u)])],
               color="accent", width=1.3, arrow="->")
    for d, name, pos in ((0, r"1,\ 0^\circ \text{ and } 720^\circ", "above right"), (180, r"k,\ 180^\circ", "above right"),
                         (360, r"-1,\ 360^\circ", "above left"), (540, r"-k,\ 540^\circ", "below right")):
        q = lift(d)
        r.point((q[0], q[3]), name, pos=pos, gap=3, size="footnotesize")
