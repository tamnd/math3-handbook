"""N10, Chapter 3, fig:stm-tangle. The homoclinic tangle of the forced pendulum theta'' + sin theta = 0.2 cos t.

The four branches of the saddle of the time-2 pi map (n10stmpend) are grown by three full images of a fundamental
segment and the image of the first part (up to the exponent 0.6) of a fourth, refined to the step 0.02 where
|v| <= 2.6. The program checks invariance (P of points on the first 8 length units of a branch lies within 0.02 of
the computed branch), and counts the crossings of the unstable and stable branches on the cylinder: there are
more than 40 for each separatrix. The saddle sits at theta_s = 3.0415 (pi - 0.1 to first order), and the curves are drawn on
one turn theta_s - 2 pi <= theta <= theta_s of the cylinder, cut where they wrap around.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style
from n10tick import halo_ticks
from n10stmpend import MS, MU, P, PL, PR, VS, VU, Pinv, branch, crossings

VMAX = 2.6
TS = float(PR[0])
assert abs(TS - (math.pi - 0.1)) < 0.01


def keep(z):
    return abs(z[1]) <= VMAX


UUP = branch(P, PL, VU, MU, 4, 0.02, keep, last=0.6)
SUP = branch(Pinv, PR, VS, 1 / MS, 4, 0.02, keep, last=0.6)
ULO = branch(P, PR, -VU, MU, 4, 0.02, keep, last=0.6)
SLO = branch(Pinv, PL, -VS, 1 / MS, 4, 0.02, keep, last=0.6)


def wrap(C):
    W = np.array(C, float)
    W[:, 0] = (W[:, 0] - TS) % (2 * math.pi) + TS - 2 * math.pi
    return W


def arclen(C):
    return np.concatenate([[0], np.cumsum(np.hypot(*np.diff(C, axis=0).T))])


def dist(z, C):
    return float(np.min(np.hypot(C[:, 0] - z[0], C[:, 1] - z[1])))


for C, g in ((UUP, P), (ULO, P), (SUP, Pinv), (SLO, Pinv)):
    L = arclen(C)
    assert L[-1] > 35
    W = wrap(C)
    for z in C[(L > 0.2) & (L < 8)][::10]:
        assert dist(wrap(g(z)[None, :])[0], W) < 0.02


def pieces(C):
    """Runs of the wrapped curve inside |v| <= VMAX, cut where theta jumps."""
    W = wrap(C)
    out, cur = [], []
    for k, z in enumerate(W):
        if not keep(z) or (cur and abs(z[0] - cur[-1][0]) > math.pi):
            if len(cur) > 1:
                out.append(cur)
            cur = [] if not keep(z) else [tuple(z)]
            continue
        cur.append(tuple(z))
    if len(cur) > 1:
        out.append(cur)
    return out


def thin(C, d=0.03):
    out = [C[0]]
    for z in C[1:]:
        if math.dist(z, out[-1]) >= d:
            out.append(z)
    if out[-1] != C[-1]:
        out.append(C[-1])
    return out


NX = []
for U, S in ((UUP, SUP), (ULO, SLO)):
    pu = [np.array(p) for p in pieces(U)]
    ps = [np.array(p) for p in pieces(S)]
    n = sum(len(crossings(a, b)) for a in pu for b in ps)
    NX.append(n)
print("NX", NX)
assert min(NX) > 40

ALT = ("One turn of the cylinder, from the saddle near theta = -pi to the saddle near theta = pi, with v from -2.6 "
       "to 2.6. Accent and grey curves leave and enter the saddle at the left and right edges above and below the "
       "axis. On the left they run in narrow bundles; on the right half, between theta = 1 and the right saddle, "
       "they swing out in long loops that cross each other many times and fold back, filling a band around the "
       "separatrices of the unforced pendulum.")


@figure("n10-stm-tangle", size=(FULL, 3.1), aspect="auto", alt=ALT)
def tangle(c):
    c.view(TS - 2 * math.pi, TS + 0.3, -VMAX, VMAX + 0.3)
    c.axes(TS - 2 * math.pi, TS, -VMAX, VMAX, xticks=[-2, -1, 1, 2], xticklabels=["-2", "-1", "1", ""],
           yticks=[-1, 1], xlabel=r"\theta", ylabel="v", over=0.2)
    for C in (SUP, SLO):
        for p in pieces(C):
            c.path(thin(p), color="muted", width=style.VECTOR)
    for C in (UUP, ULO):
        for p in pieces(C):
            c.path(thin(p), color="accent", width=style.VECTOR)
    for x in (TS - 2 * math.pi, TS):
        c.segment((x, -VMAX), (x, VMAX), color="muted", width=style.CONSTR, dash="dashed")
    c.point((TS, 0), r=1.8)
    c.point((TS - 2 * math.pi, 0), r=1.8)
    halo_ticks(c)
