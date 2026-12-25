"""N10, Chapter 3, fig:stm-homoclinic. A transverse homoclinic point of the forced pendulum.

The map is the time-2 pi map of theta'' + sin theta = 0.2 cos t (n10stmpend). The program checks that the saddle is a
fixed point to 1e-12, near (pi - 0.1, 0) as the linear theory predicts, with the multipliers 531.3 and 1/531.3 (their
product is 1, since the flow preserves area). It computes the upper branch of the unstable manifold of the saddle at
the left (theta = -pi - 0.1) and the upper branch of the stable manifold of the same saddle at the right, checks
that they cross at exactly two points inside the window, at angles above 0.3 rad, and that the image and preimage of
the crossing x lie within 0.06 of the saddle. Further images are not drawn: an error of 1e-10 grows by the factor 531
at each step, so the computed orbit leaves the saddle after a few more steps, while the true one tends to it.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from n10tick import halo_ticks
from n10stmpend import MS, MU, P, PL, PR, VS, VU, Pinv, angle, branch, crossings

assert np.abs(P(PR) - PR).max() < 1e-12
assert abs(PR[0] - (np.pi - 0.1)) < 3e-3 and abs(PR[1]) < 1e-9
assert round(MU, 1) == 531.3 and abs(MU * MS - 1) < 1e-6

X0, X1, Y0, Y1 = -3.5, 3.5, -0.5, 2.3


def win(z):
    return X0 <= z[0] <= X1 and Y0 <= z[1] <= Y1


U = branch(P, PL, VU, MU, 3, 0.01, win)
S = branch(Pinv, PR, VS, 1 / MS, 3, 0.01, win)


def cut(C):
    """The curve from its start to the first point where it leaves the window."""
    k = next(i for i, z in enumerate(C) if not win(z))
    return C[:k + 1]


U, S = cut(U), cut(S)
CR = crossings(U, S)
CR = [c for c in CR if np.linalg.norm(c[2] - PL) > 0.2 and np.linalg.norm(c[2] - PR) > 0.2]
assert len(CR) == 2
assert all(angle(U, i, S, j) > 0.3 for i, j, _ in CR)
X = min((c[2] for c in CR), key=lambda z: z[0])
FX, BX = P(X), Pinv(X)
assert np.linalg.norm(FX - PR) < 0.06 and np.linalg.norm(BX - PL) < 0.06
OTHER = max((c[2] for c in CR), key=lambda z: z[0])

ALT = ("The (theta, v) plane from -3.5 to 3.5. An accent curve leaves the saddle at the left, rises in an arch to v "
       "about 2, and comes down at the right; a grey curve leaves the saddle at the right and arches back to the "
       "left a little lower. They cross twice, near theta = -2.4 and theta = 2.2. An open circle marks the left "
       "crossing x, and a dot close to the right saddle marks its image; its preimage is so close to the left saddle "
       "that the two dots fall together.")


@figure("n10-stm-homoclinic", size=(FULL, 2.3), alt=ALT)
def homoclinic(c):
    c.view(X0, X1 + 0.2, Y0, Y1 + 0.2)
    c.axes(X0, X1, Y0, Y1, xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2], xlabel=r"\theta", ylabel="v", over=0.15)
    c.path([tuple(z) for z in S], color="muted", width=style.CURVE)
    c.path([tuple(z) for z in U], color="accent", width=style.CURVE)
    for p in (PL, PR):
        c.point(tuple(p), r=1.8)
    c.point(tuple(OTHER), r=1.3)
    c.point(tuple(X), r=2.0, hollow=True, label="x", pos="above left")
    c.point(tuple(FX), r=1.3, label="f(x)", pos="above right")
    c.point(tuple(BX), r=1.3)
    c.label((-3.1, 0.3), "f^{-1}(x)", pos="left")
    halo_ticks(c)
