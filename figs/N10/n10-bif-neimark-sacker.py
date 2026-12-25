"""N10, Chapter 5, fig:bif-neimark-sacker. The Neimark-Sacker bifurcation of the delayed logistic map.

The map (x, y) -> (y, mu y (1 - x)) has the fixed point (p, p), p = 1 - 1/mu, with multipliers of modulus
sqrt(mu - 1), which cross the unit circle at mu = 2 at e^{+-i pi/3} (ex:bif-delayed-logistic). The program checks
that the orbit of (p + 0.05, p) tends to (p, p) for mu = 1.95, and that for mu = 2.1 the orbits of (p + 0.01, p) and
(p + 0.35, p) approach the same closed curve, which it draws by sorting points of the attractor by their angle
about (p, p). For the rotation number it sums the clockwise angle increments about (p, p) over 20000 steps after a
transient of 5000, and checks the values 0.1648, 0.1618, 0.1561 at mu = 2.02, 2.05, 2.1 and the value 1/7 on
[2.18, 2.2], where the orbit is an attracting 7-cycle, and 1/8 at mu = 2.24.
"""

import math

from mhb.figlib import FULL, figure, style


def step(mu, x, y):
    return y, mu * y * (1 - x)


def orbit(mu, x, y, n):
    out = [(x, y)]
    for _ in range(n):
        x, y = step(mu, x, y)
        out.append((x, y))
    return out


def rotation(mu, n=20000, transient=5000):
    """Turns per step, clockwise, about (p, p), after the transient, from (p + 0.01, p)."""
    p = 1 - 1 / mu
    x, y = p + 0.01, p
    for _ in range(transient):
        x, y = step(mu, x, y)
    a, tot = math.atan2(y - p, x - p), 0.0
    for _ in range(n):
        x, y = step(mu, x, y)
        b = math.atan2(y - p, x - p)
        tot += (a - b + math.pi) % (2 * math.pi) - math.pi
        a = b
    return tot / (2 * math.pi * n)


# (a) mu = 1.95 spirals in
P1 = 1 - 1 / 1.95
A = orbit(1.95, P1 + 0.05, P1, 400)
assert math.hypot(A[-1][0] - P1, A[-1][1] - P1) < 1e-3
assert abs(math.sqrt(0.95) - 0.9747) < 1e-4
# (b) mu = 2.1: two orbits approach one curve
P2 = 1 - 1 / 2.1
IN = orbit(2.1, P2 + 0.01, P2, 6000)
OUT = orbit(2.1, P2 + 0.35, P2, 6000)
TAIL = IN[-1500:]
CURVE = sorted(TAIL, key=lambda q: math.atan2(q[1] - P2, q[0] - P2))
CURVE.append(CURVE[0])


def dist(q):
    return min(math.hypot(q[0] - c[0], q[1] - c[1]) for c in CURVE)


assert max(dist(q) for q in OUT[-50:]) < 2e-3
assert all(math.hypot(q[0] - P2, q[1] - P2) > 0.1 for q in TAIL)   # the curve stays away from (p, p)
# (c) rotation numbers
for mu, rho in ((2.02, 0.1648), (2.05, 0.1618), (2.1, 0.1561)):
    assert abs(rotation(mu) - rho) < 1e-4
for mu in (2.18, 2.19, 2.2):
    assert abs(rotation(mu, 7 * 2800) - 1 / 7) < 1e-9
    q = orbit(mu, 1 - 1 / mu + 0.01, 1 - 1 / mu, 5000)[-1]
    q7 = orbit(mu, q[0], q[1], 7)
    assert math.hypot(q7[-1][0] - q[0], q7[-1][1] - q[1]) < 1e-9 < math.hypot(q7[1][0] - q[0], q7[1][1] - q[1])
assert abs(rotation(2.24, 8 * 2500) - 1 / 8) < 1e-9   # an 8-cycle at mu = 2.24
MUS = [2.0 + 0.0025 * k for k in range(2, 101)]
ROT = [rotation(mu, 6000, 4000) for mu in MUS]

ALT = ("Three panels. (a) Dots of an orbit turning clockwise around a cross and closing in on it. (b) Dots of two "
       "orbits, one from near the cross and one from farther out, approaching a closed curve drawn in the accent "
       "colour around the cross. (c) Dots of the rotation number against mu from 2 to 2.25, decreasing from 1/6, "
       "with flat steps, at 1/7 around mu = 2.19, at a value between 1/7 and 1/8 near mu = 2.23 and at 1/8 near mu = "
       "2.24.")


def plane(c, lo, hi):
    w = hi - lo
    c.view(lo - 0.04 * w, hi + 0.11 * w, lo - 0.04 * w, hi + 0.11 * w)
    c.axes(lo, hi, lo, hi, xlabel="x", ylabel="y", xticks=(), yticks=(), origin=(lo, lo), zero="", over=0.06 * w)


def cross(c, p, s=0.025):
    c.segment((p - s, p - s), (p + s, p + s), color="ink", width=style.VECTOR)
    c.segment((p - s, p + s), (p + s, p - s), color="ink", width=style.VECTOR)


@figure("n10-bif-neimark-sacker", size=(FULL, 2.2), panels=3, share=False, aspect="auto", alt=ALT)
def neimark_sacker(a, b, c):
    a.aspect = b.aspect = "equal"
    plane(a, P1 - 0.07, P1 + 0.07)
    for q in A[:120]:
        a.point(q, r=0.8, color="muted")
    cross(a, P1, 0.009)
    a.caption = r"$\mu = 1.95$"
    plane(b, 0.15, 0.85)
    for q in IN[:500:2] + OUT[:120]:
        if dist(q) > 0.008:   # points already on the curve would hide it
            b.point(q, r=0.8, color="muted")
    b.path(CURVE[::5] + [CURVE[0]], color="accent", width=style.CURVE)
    cross(b, P2)
    b.caption = r"$\mu = 2.1$"
    c.view(1.985, 2.27, 0.115, 0.182)
    c.axes(2.0, 2.25, 0.12, 0.17, xlabel=r"\mu", ylabel="", xticks=(2.0, 2.1, 2.2), yticks=(1 / 8, 1 / 7, 1 / 6),
           yticklabels=(r"$\frac18$", r"$\frac17$", r"$\frac16$"), origin=(2.0, 0.12), zero="", over=0.01)
    c.segment((2.0, 1 / 7), (2.25, 1 / 7), color="muted", width=style.CONSTR, dash="dashed")
    for m, r in zip(MUS, ROT):
        c.point((m, r), r=0.9, color="accent")
    c.caption = "rotation number"
