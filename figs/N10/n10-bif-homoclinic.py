"""N10, Chapter 5, fig:bif-homoclinic. The homoclinic bifurcation of x' = y, y' = mu y + x - x^2 + x y.

The saddle (0, 0) has the unstable direction (1, lambda_+) with lambda_+ = (mu + sqrt(mu^2 + 4))/2. The program
follows the right branch of its unstable manifold from 1e-6 (1, lambda_+) with the Runge-Kutta method of step 0.005.
After turning clockwise around (1, 0) the branch either crosses y = 0 upwards at some 0 < x < 1, inside the stable
manifold of the saddle, or reaches x < 0 and escapes. Bisection on this gives mu_c = -0.86455 (ex:bif-homoclinic).
The program checks the two behaviours at mu = -0.92 and mu = -0.8, computes the stable periodic orbit at mu = -0.92
from (1.1, 0), and checks the period 10.25 at mu_c - 0.01 and the slope 1/lambda_+ = 1.52 of the periods against
-ln(mu_c - mu) (exr:bif-homoclinic-period).
"""

import math

from mhb.figlib import FULL, figure, style

from n10bif import clip, down_crossings, rk4

H = 0.005
X0, X1, Y0, Y1 = -0.45, 1.75, -0.85, 0.85


def field(mu):
    return lambda p: (p[1], mu * p[1] + p[0] - p[0] ** 2 + p[0] * p[1])


def branch(mu, tmax=60.0):
    """The right branch of the unstable manifold of (0, 0), and -1 (wound inside), +1 (escaped) or 0."""
    lp = (mu + math.sqrt(mu * mu + 4)) / 2
    F = field(mu)
    p = (1e-6, 1e-6 * lp)
    out = [p]
    for _ in range(int(tmax / H)):
        q = rk4(F, p, H, 1)[1]
        out.append(q)
        if q[0] < 0 or abs(q[1]) > 3:
            return out, 1
        if p[1] < 0 <= q[1] and 0 < q[0] < 1:
            return out, -1
        p = q
    return out, 0


assert branch(-0.92)[1] == -1 and branch(-0.8)[1] == 1
lo, hi = -0.92, -0.8
for _ in range(34):
    m = (lo + hi) / 2
    if branch(m)[1] < 0:
        lo = m
    else:
        hi = m
MUC = (lo + hi) / 2
assert abs(MUC - (-0.86455)) < 5e-6


def period(mu):
    pts = rk4(field(mu), (1.1, 0.0), H, int(400 / H))
    ts = []
    for k, ((a, b), (c, d)) in enumerate(zip(pts, pts[1:])):
        if b > 0 >= d:
            ts.append((k + b / (b - d)) * H)
    return ts[-1] - ts[-2], pts


T2, _ = period(MUC - 1e-2)
T3, _ = period(MUC - 1e-3)
assert abs(T2 - 10.25) < 0.01 and abs((T3 - T2) / math.log(10) - 1.52) < 0.02
LP = (MUC + math.sqrt(MUC * MUC + 4)) / 2
assert abs(1 / LP - 1.52) < 0.005

_, PTS = period(-0.92)
CYC = PTS[-int(12 / H):]
assert min(math.hypot(q[0] - 1, q[1]) for q in CYC) > 0.2

# the branches drawn: wound in at -0.92 (continued onto the cycle), the loop at mu_c, the escape at -0.8
BA = rk4(field(-0.92), branch(-0.92)[0][-1], H, int(40 / H))
BA = branch(-0.92)[0] + BA[1:]
LOOP, _ = branch(MUC)
assert math.hypot(*LOOP[-1]) < 0.05 or min(math.hypot(*q) for q in LOOP[len(LOOP) // 2:]) < 0.05
BC, _ = branch(-0.8)
BC = BC + rk4(field(-0.8), BC[-1], H, int(3 / H))[1:]   # on past the saddle, out of the picture

ALT = ("Three phase portraits with a saddle at the origin and a hollow dot at (1, 0). (a) The curve leaving the "
       "saddle to the right turns clockwise around (1, 0) and winds onto a closed orbit drawn in the accent colour. "
       "(b) The curve leaving the saddle goes around (1, 0) and comes back into the saddle, forming a loop. (c) The "
       "curve goes around (1, 0), leaves the picture at the bottom, comes back in below the saddle and leaves it "
       "again on the left.")


@figure("n10-bif-homoclinic", size=(FULL, 2.1), panels=3, share=False, aspect="auto", alt=ALT)
def homoclinic(a, b, c):
    a.aspect = b.aspect = c.aspect = "equal"
    for cv, pts, cap in ((a, BA, r"$\mu = -0.92$"), (b, LOOP, r"$\mu = \mu_c$"), (c, BC, r"$\mu = -0.8$")):
        cv.view(X0 - 0.03, X1 + 0.15, Y0 - 0.03, Y1 + 0.15)
        cv.axes(X0, X1, Y0, Y1, xlabel="x", ylabel="y", xticks=(1,), yticks=(), zero="", over=0.1)
        for piece in clip(pts[::4], X0, X1, Y0, Y1):
            cv.path(piece, color="ink", width=style.VECTOR)
        cv.point((0, 0), r=1.6)
        cv.point((1, 0), r=1.6, hollow=True)
        cv.caption = cap
    a.path(CYC[::4], color="accent", width=style.CURVE)
