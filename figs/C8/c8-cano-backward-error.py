"""C8, Chapter 8, fig:cano-backward-error. Symplectic Euler with h = 0.5 and the modified Hamiltonian.

400 steps from q = 1, p = 0 for the pendulum. K = H - (h/2) p sin q. The program asserts that the largest change of K at
the points is less than a third of the largest change of H, and that K is kept exactly in the linear case.
"""

import math

from canokit import energy, level, run, symplectic_euler

from mhb.figlib import figure, style

STEP = 0.5
PTS = run(symplectic_euler, 1.0, 0.0, STEP, 400)
E0 = energy(1.0, 0.0)


def K(q, p):
    return energy(q, p) - STEP / 2 * p * math.sin(q)


DH = max(abs(energy(*z) - E0) for z in PTS)
DK = max(abs(K(*z) - E0) for z in PTS)
assert DK < DH / 3
q, p = 0.3, 0.8
p1 = p - STEP * q
q1 = q + STEP * p1
assert abs((p1 * p1 - STEP * q1 * p1 + q1 * q1) - (p * p - STEP * q * p + q * q)) < 1e-14


def solid(n=240):
    """The level K = E0 in polar form, by bisection on each ray from the origin."""
    out = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        lo, hi = 0.0, 1.8
        for _ in range(60):
            mid = (lo + hi) / 2
            if K(mid * math.cos(t), mid * math.sin(t)) < E0:
                lo = mid
            else:
                hi = mid
        out.append((lo * math.cos(t), lo * math.sin(t)))
    return out


SOLID = solid()
assert max(abs(K(*z) - E0) for z in SOLID) < 1e-12

ALT = ("Two closed curves about the origin through the same point on the q-axis. The dashed one is close to a circle. "
       "The solid one is an oval that leans to the upper right. The computed points lie on or close to the solid curve.")


@figure("c8-cano-backward-error", size=(4.4, 2.9), alt=ALT)
def backward(c):
    c.view(-1.75, 1.95, -1.4, 1.6)
    c.axes(-1.45, 1.6, -1.25, 1.3, xlabel="q", ylabel="p", xticks=(-1, 1), yticks=(-1, 1), over=0.12, zero="",
           bare=("x-1", "x1", "y-1", "y1"))
    c.path(level(E0), color="ink", width=style.VECTOR, dash="dashed")
    c.path(SOLID, color="ink", width=style.VECTOR)
    for z in PTS:
        c.point(z, color="accent", r=0.9)
    c.point((1, 0), color="ink", r=2.0)
