"""G1, Chapter 8, fig:fil-neighbourhood-filter. Members of the neighbourhood filter of a point x of the plane.

(a) Three discs about x of radii 0.4, 0.7 and 1, a filter base of N(x). (b) A square about x, turned by 20 degrees,
with half side 0.65. (c) The unit disc about x with a slit: the points at angle between 130 and 140 degrees and at
distance at least 0.35 from x are removed, so the slit does not reach x. (d) The intersection of the square and the
slit disc. Each set of (b) to (d) is star shaped about x, so the program draws it from its radial function
r(theta), the intersection with the minimum of the two. The program checks that each of these sets contains the
dashed disc of radius 0.3 about x, so each is a neighbourhood of x, and that the slit set does not contain the
point at distance 0.6 on the slit, so it is not a disc.
"""

import math

from mhb.figlib import FULL, figure

H, TURN = 0.65, math.radians(20)
S0, S1, SR = math.radians(130), math.radians(140), 0.35
D = 0.3
ANG = sorted({2 * math.pi * k / 720 for k in range(720)} | {S0, S1})


def r_square(t):
    u = t - TURN
    return H / max(abs(math.cos(u)), abs(math.sin(u)))


def r_slit(t):
    return SR if S0 <= t <= S1 else 1.0


def r_both(t):
    return min(r_square(t), r_slit(t))


def slit_pts(r):
    """The boundary of a star shaped set with a slit: the radius jumps at S0 and S1."""
    out = []
    for t in ANG:
        if t == S0:
            out.append((r(t - 1e-9) * math.cos(t), r(t - 1e-9) * math.sin(t)))
        out.append((r(t) * math.cos(t), r(t) * math.sin(t)))
        if t == S1:
            out.append((r(t + 1e-9) * math.cos(t), r(t + 1e-9) * math.sin(t)))
    return out


for r in (r_square, r_slit, r_both):
    assert all(r(t) >= D for t in ANG)
assert r_slit((S0 + S1) / 2) < 0.6 and r_both((S0 + S1) / 2) < 0.6
assert all(r_both(t) <= min(r_square(t), r_slit(t)) for t in ANG)


def circle_pts(r, n=120):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]


ALT = ("Four panels round a point x. (a) Three discs about x, tinted darker inward. (b) A tilted square about x. "
       "(c) A disc about x with a thin wedge cut out on its upper left; the cut stops short of x. (d) The part of "
       "the square inside the cut disc: the square with a notch at its upper left corner. In (b), (c) and (d) a "
       "small dashed disc about x lies inside the set.")


@figure("g1-fil-neighbourhood-filter", size=(FULL, 1.55), panels=4, alt=ALT)
def nbhd(a, b, c, d):
    for cv in (a, b, c, d):
        cv.view(-1.1, 1.1, -1.1, 1.1)
    for r, k in ((1.0, 0.88), (0.7, 0.76), (0.4, 0.62)):
        a.region(circle_pts(r), color="accent", k=k, edge="accent")
    b.region(slit_pts(r_square), color="accent", k=0.8, edge="accent")
    c.region(slit_pts(r_slit), color="accent", k=0.8, edge="accent")
    d.region(slit_pts(r_both), color="accent", k=0.7, edge="accent")
    for cv in (b, c, d):
        cv.path(circle_pts(D), color="ink", width=0.5, dash="dashed", closed=True)
    for cv in (a, b, c, d):
        cv.point((0, 0), r=1.3)
        cv.label((0, 0), "x", pos="below right", size="scriptsize", gap=2)
