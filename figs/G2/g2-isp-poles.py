"""G2, Chapter 3, fig:isp-poles.

The 26 poles of the rotation group O of the cube on the unit sphere, in three orbits: 6 poles of order 4 (the
centres of the faces), 8 of order 3 (the vertices) and 12 of order 2 (the midpoints of the edges).

The method: the program checks the orbit sizes 24/4 = 6, 24/3 = 8, 24/2 = 12 and the pole equation
2(1 - 1/24) = (1 - 1/4) + (1 - 1/3) + (1 - 1/2).
"""

import itertools
import math
from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import figure
from ispkit import eye

VIEW = (-58, 24)
P4 = [s * e for e in np.eye(3) for s in (1, -1)]
P3 = [np.array(s) / math.sqrt(3) for s in itertools.product((1, -1), repeat=3)]
P2 = [np.array(v) / math.sqrt(2) for v in set(itertools.permutations((1, 1, 0))) | set(itertools.permutations((1, -1, 0)))
      | set(itertools.permutations((-1, -1, 0)))]
assert (len(P4), len(P3), len(P2)) == (24 // 4, 24 // 3, 24 // 2)
assert 2 * (1 - Fr(1, 24)) == (1 - Fr(1, 4)) + (1 - Fr(1, 3)) + (1 - Fr(1, 2))

ALT = ("A sphere with three great circles of the cube drawn on it. Six square dots at the face centres, eight "
       "round dots at the vertices and twelve small dots at the edge midpoints. Dots on the hidden half are hollow.")


def great(n, k=200):
    n = np.asarray(n, float)
    a = np.cross(n, [0.3, 0.5, 0.8])
    a /= np.linalg.norm(a)
    b = np.cross(n, a)
    return [math.cos(t) * a + math.sin(t) * b for t in np.linspace(0, 2 * math.pi, k)]


@figure("g2-isp-poles", size=(2.6, 2.5), view=VIEW, alt=ALT)
def poles(c):
    e = eye(VIEW)
    c.path(great(e), color="ink", width=0.6)
    for n in np.eye(3):
        pts = great(n, 241)
        run = []
        for p in pts + [None]:
            front = p is not None and p @ e >= 0
            if run and (p is None or front != (run[-1] @ e >= 0)):
                c.path(run + ([p] if p is not None else []), color="muted", width=0.4,
                       dash="solid" if run[-1] @ e >= 0 else "dashed")
                run = []
            if p is not None:
                run.append(p)
    for pts, col, r in ((P4, "series3", 2.4), (P3, "series1", 2.0), (P2, "series2", 1.5)):
        for p in pts:
            c.point(p, color=col, r=r, hollow=bool(p @ e < 0))
    c.label(P4[4] * 1.0, r"4", pos="above", color="series3")
    c.label(P3[0], r"3", pos="right", color="series1")
    c.label(np.array([1, 0, 1]) / math.sqrt(2), r"2", pos="above right", color="series2")
