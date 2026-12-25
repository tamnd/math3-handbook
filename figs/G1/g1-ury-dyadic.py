"""G1, Chapter 7, fig:ury-dyadic. The nested open sets U_r of the Urysohn lemma for the dyadic rationals.

A and B are closed discs of radius 0.3 about (-1.5, 0) and (1.5, 0). For the picture the set U_r is the level set
{g < t_r} of the metric function g = d(x, A) / (d(x, A) + d(x, B)) of Section 7.1, with t_r increasing in r, t_1 = 1
(so U_1 is the complement of B) and t_{1/2} = 1/2 (so U_{1/2} is the half plane x < 0). Panel (a) draws the
boundaries of U_0, U_{1/2} and U_1, the sets after one step of the proof. Panel (b) draws all nine sets for the
denominator 8; the sets of the last step are dashed. The curves for t < 1/2 go round A and those for t > 1/2 go
round B. The program finds each curve by bisection along rays, after it checks that each ray crosses the level
once, and it checks that each curve lies in the frame and that t_r increases, so that the closure of U_r lies in
U_s for r < s.
"""

import math

from mhb.figlib import FULL, figure

AC, BC, RAD = (-1.5, 0.0), (1.5, 0.0), 0.3
T = {0: 0.03, 1: 0.09, 2: 0.17, 3: 0.25, 4: 0.5, 5: 0.75, 6: 0.83, 7: 0.91, 8: 1.0}   # t for r = k/8
VIEW = (-3.7, 3.7, -1.75, 1.75)


def dA(p):
    return max(math.dist(p, AC) - RAD, 0)


def dB(p):
    return max(math.dist(p, BC) - RAD, 0)


def root(h, lo, hi):
    vals = [h(lo + (hi - lo) * k / 400) for k in range(401)]
    assert sum(1 for u, v in zip(vals, vals[1:]) if (u < 0) != (v < 0)) == 1
    for _ in range(60):
        mid = (lo + hi) / 2
        if (h(lo) < 0) == (h(mid) < 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def level(t):
    """The curve g = t: round A for t < 1/2, round B for t > 1/2, the line x = 0 for t = 1/2."""
    if t == 0.5:
        return [(0.0, VIEW[2]), (0.0, VIEW[3])]
    if t == 1.0:
        return [(BC[0] + RAD * math.cos(a), RAD * math.sin(a)) for a in [2 * math.pi * k / 120 for k in range(120)]]
    c, near, far, s = (AC, dA, dB, t) if t < 0.5 else (BC, dB, dA, 1 - t)
    pts = []
    for k in range(180):
        a = 2 * math.pi * k / 180
        u = (math.cos(a), math.sin(a))

        def h(r):
            p = (c[0] + r * u[0], c[1] + r * u[1])
            return (1 - s) * near(p) - s * far(p)

        r = root(h, RAD / 2, 2.5)
        pts.append((c[0] + r * u[0], c[1] + r * u[1]))
    return pts


assert all(T[k] < T[k + 1] for k in range(8))
CURVES = {k: level(t) for k, t in T.items()}
for k, pts in CURVES.items():
    g = [dA(p) / (dA(p) + dB(p)) for p in pts]
    assert all(abs(v - T[k]) < 1e-9 for v in g)
    assert all(VIEW[0] < p[0] < VIEW[1] and VIEW[2] <= p[1] <= VIEW[3] for p in pts)
ALT = ("Two panels, each with a disc A on the left and a disc B on the right. Left: a closed curve just round A, a "
       "vertical line in the middle, and the edge of B, the edges of three sets. Right: nine nested curves, four "
       "round A, the vertical line, three round B, and the edge of B itself; the curves of the last step are dashed.")


def sets(c, ks, dashed=()):
    c.view(*VIEW)
    c.polygon([(VIEW[0], VIEW[2]), (VIEW[1], VIEW[2]), (VIEW[1], VIEW[3]), (VIEW[0], VIEW[3])], color="muted",
              width=0.5)
    c.circle(AC, RAD, color="ink", width=0.6, fill="light")
    c.circle(BC, RAD, color="ink", width=0.6, fill="light")
    c.label(AC, "A", pos="center", size="scriptsize")
    c.label(BC, "B", pos="center", size="scriptsize")
    for k in ks:
        if k == 8:
            continue
        c.path(CURVES[k], color="accent", width=0.7, closed=k != 4, dash="dashed" if k in dashed else "solid")


@figure("g1-ury-dyadic", size=(FULL, 1.75), panels=2, alt=ALT)
def dyadic(a, b):
    sets(a, (0, 4, 8))
    a.label((AC[0], 0.62), "U_0", pos="center", size="scriptsize", color="accent")
    a.label((-0.75, 1.35), "U_{1/2}", pos="center", size="scriptsize", color="accent")
    a.label((2.45, 1.35), "U_1 = X \\setminus B", pos="center", size="scriptsize")
    sets(b, range(9), dashed=(1, 3, 5, 7))
    b.label((-0.75, 1.45), "U_{1/2}", pos="center", size="scriptsize", color="accent")
