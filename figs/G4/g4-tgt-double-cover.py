"""G4, Chapter 2, fig:tgt-double-cover.

Two panels. (a) The unit sphere, drawn half transparent, with a disc of angular radius 0.35 about the point p of
longitude -110 degrees and latitude 35 degrees and a disc of angular radius 0.25 about -p. The boundary circle of
each disc is c(t) = cos(r) q + sin(r) (cos t e1 + sin t e2) with (e1, e2) = tangent_frame(q), q = p or -p; since
(e1, e2, q) is a positive basis, each circle runs counterclockwise as seen from outside the sphere, and an arrow marks
that sense. (b) The images of the two circles in the affine chart phi_3[x : y : z] = (x/z, y/z) of RP^2. Both
surround the point phi_3(p) = phi_3(-p), with opposite senses.

The program checks that both frames are positive, and that the signed areas of the two image curves (by the shoelace
formula) have opposite signs: the antipodal map reverses the orientation, as in @eq:tgt-double-cover-det.
"""

import math

import numpy as np

from g4kit import Scene, grid, sphere, tangent_frame
from mhb.figlib import FULL, figure

P = sphere(math.radians(-110), math.radians(35))
TS = np.linspace(0, 2 * math.pi, 121)


def circle(q, r):
    e1, e2 = tangent_frame(q)
    assert np.linalg.det(np.column_stack([e1, e2, q])) > 0.99
    return [math.cos(r) * q + math.sin(r) * (math.cos(t) * e1 + math.sin(t) * e2)
            for t in TS]


def phi3(x):
    return np.array([x[0] / x[2], x[1] / x[2]])


def area(pts):
    x, y = np.array(pts).T
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


CP, CM = circle(P, 0.35), circle(-P, 0.25)
IP, IM = [phi3(x) for x in CP], [phi3(x) for x in CM]
assert area(IP) * area(IM) < 0
assert np.allclose(phi3(P), phi3(-P))

S = grid(sphere, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 36, 18)
ALT = ("Two panels. On the left, a half transparent sphere with a small disc about a point p on its upper left "
       "front and a smaller disc about the opposite point minus p at the back, each with an arrow on its boundary "
       "circle. On the right, the plane of the affine chart with two nested closed curves about one point, the outer "
       "one from the disc at p and the inner one from the disc at minus p; their arrows turn in opposite senses.")


def disc(c, q):
    return np.array([[q, x] for x in c])


@figure("g4-tgt-double-cover", size=(FULL, 2.6), panels=2, view=(-55, 22), share=False, alt=ALT)
def double_cover(a, b):
    s = Scene(a)
    s.surface(S, color="series4", edge="series4", width=0.05, k=(0.35, 0.85), opacity=0.4)
    s.surface(disc(CM, -P * 1.002), color="series2", edge="series2", width=0.0, k=(0.6, 0.7), opacity=0.8)
    s.curve(CM, color="series2", width=0.9)
    s.arrow(CM[26], CM[32], color="series2", width=1.1)
    s.draw()
    s = Scene(a)
    s.surface(disc(CP, P * 1.002), color="series1", edge="series1", width=0.0, k=(0.6, 0.7), opacity=0.8)
    s.curve(CP, color="series1", width=0.9)
    s.arrow(CP[26], CP[32], color="series1", width=1.1)
    s.draw()
    s = Scene(a)
    s.dot(P, r=0.03)
    s.dot(-P, r=0.025)
    s.draw()
    a.label(P, r"\mathbf{p}", pos="above left")
    a.label(-P, r"-\mathbf{p}", pos="below right", halo=True)
    b.region(IP, color="series1", k=0.8)
    b.path(IP, color="series1", width=0.9, closed=True)
    b.region(IM, color="series2", k=0.6)
    b.path(IM, color="series2", width=0.9, closed=True)
    b.path(IP[26:33], arrow="->", color="series1", width=1.1)
    b.path(IM[26:33], arrow="->", color="series2", width=1.1)
    b.path(IP[86:93], arrow="->", color="series1", width=1.1)
    b.path(IM[86:93], arrow="->", color="series2", width=1.1)
    b.point(phi3(P))
    b.label(phi3(P), r"\varphi_3(\pm \mathbf{p})", pos="below", size="footnotesize")
