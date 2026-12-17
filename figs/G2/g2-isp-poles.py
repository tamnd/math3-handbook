"""G2, Chapter 3, fig:isp-poles.

The 62 poles of the icosahedral group on the unit sphere, with the edges of the icosahedron drawn on the sphere as
arcs of great circles: the 12 vertices (poles of the rotations of order 5, large dots), the 20 points over the
centres of the faces (order 3, middle dots) and the 30 points over the midpoints of the edges (order 2, small dots).
Dots and arcs on the far side are hollow or dashed.

The method: the program checks the counts 12, 20, 30, that the turns by 2 pi/5, 2 pi/3 and pi about these points
map the icosahedron to itself, that no point is a pole of two kinds, and the count of Section 3.5:
2 (1 - 1/60) = (1 - 1/5) + (1 - 1/3) + (1 - 1/2).
"""

import math
from fractions import Fraction

import numpy as np

from mhb.figlib import figure
from solidkit import eye, rotation, solid

VIEW = (-20, 22)
V, F, E = solid("icosahedron")


def unit(X):
    X = np.asarray(X, float)
    return X / np.linalg.norm(X, axis=-1, keepdims=True)


P5 = V
P3 = unit([V[f].mean(axis=0) for f in F])
P2 = unit([(V[i] + V[j]) / 2 for i, j in E])
assert (len(P5), len(P3), len(P2)) == (12, 20, 30)
ALL = np.vstack([P5, P3, P2])
assert min(np.linalg.norm(ALL[i] - ALL[j]) for i in range(62) for j in range(i)) > 0.1
for P, n in ((P5, 5), (P3, 3), (P2, 2)):
    for p in P:
        R = rotation(p, 2 * math.pi / n)
        assert all(np.linalg.norm(V - R @ v, axis=1).min() < 1e-9 for v in V)
assert 2 * (1 - Fraction(1, 60)) == sum(1 - Fraction(1, n) for n in (5, 3, 2))

ALT = ("A sphere drawn as a circle, with the edges of an inscribed icosahedron pushed out onto it as curved arcs, "
       "dashed on the far side. Large dots mark the 12 vertices, middle dots the 20 centres of the curved triangles, "
       "and small dots the 30 midpoints of the arcs; the dots on the far side are hollow.")


@figure("g2-isp-poles", size=(3.0, 3.0), view=VIEW, alt=ALT)
def poles(c):
    e = eye(VIEW)
    c.circle((0, 0), 1.0, color="ink", width=0.6)
    for i, j in E:
        a, b = V[i], V[j]
        w = math.acos(np.clip(a @ b, -1, 1))
        t = np.linspace(0, 1, 40)
        arc = (np.outer(np.sin((1 - t) * w), a) + np.outer(np.sin(t * w), b)) / math.sin(w)
        front = arc @ e >= 0
        k = 0
        while k < len(t) - 1:
            m = k
            while m < len(t) - 1 and front[m + 1] == front[k]:
                m += 1
            m = max(m, k + 1)
            if front[k]:
                c.path(arc[k:m + 1], color="ink", width=0.6)
            else:
                c.path(arc[k:m + 1], color="light", width=0.4, dash="dashed")
            k = m
    for P, r, col in ((P2, 1.3, "series3"), (P3, 2.0, "series1"), (P5, 2.8, "series2")):
        for p in P:
            c.point(p, color=col if p @ e >= 0 else "muted", hollow=p @ e < 0, r=r)
