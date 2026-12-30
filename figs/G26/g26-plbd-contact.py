"""G26, Chapter 10, fig:plbd-contact. Step 2 (e), (f) of the proof of thm:plbd-symmetric-sections.

P is a symmetric convex region in the plane v-perp: here an ellipse with centre 0. T is a triangle with three
vertices on the boundary of P (contact points) and with 0 in its interior. The odd function ||x||_T - ||-x||_T on the
unit circle has a zero x, found by bisection, and y = x/||x||_T lies on the boundary of T and on that of -T. The
program checks that the vertices lie on the boundary of P, that 0 is interior to T, and that ||y||_T = ||-y||_T = 1.
"""

import math

import numpy as np

from mhb.figlib import figure

SA, SB, ROT = 1.35, 0.85, math.radians(20)
R = np.array([[math.cos(ROT), -math.sin(ROT)], [math.sin(ROT), math.cos(ROT)]])


def ell(s):
    return R @ np.array([SA * math.cos(s), SB * math.sin(s)])


def in_ell(p):
    q = R.T @ p
    return (q[0] / SA) ** 2 + (q[1] / SB) ** 2


C = np.array([ell(math.radians(s)) for s in (75, 195, 320)])       # the contact points, counterclockwise
NORM = np.array([np.linalg.solve(np.array([C[k], C[(k + 1) % 3]]), np.ones(2)) for k in range(3)])


def gauge(x):
    """The gauge of T = {z : <n_k, z> <= 1 for k = 0, 1, 2}; 0 is interior, so this is the largest <n_k, x>."""
    return float(np.max(NORM @ x))


for c in C:
    assert np.allclose(in_ell(c), 1)
for k in range(3):
    assert np.allclose(NORM[k] @ C[k], 1) and np.allclose(NORM[k] @ C[(k + 1) % 3], 1)
assert gauge(np.zeros(2)) == 0 and all(gauge(u) > 0 for u in np.eye(2)) and all(gauge(-u) > 0 for u in np.eye(2))


def f(th):
    u = np.array([math.cos(th), math.sin(th)])
    return gauge(u) - gauge(-u)


lo, hi = 0.0, math.pi                                     # f(pi) = -f(0), so f has a zero in [0, pi]
assert f(lo) * f(hi) <= 0
for _ in range(80):
    mid = (lo + hi) / 2
    if f(lo) * f(mid) <= 0:
        hi = mid
    else:
        lo = mid
X = np.array([math.cos(lo), math.sin(lo)])
Y = X / gauge(X)
assert np.allclose(gauge(Y), 1) and np.allclose(gauge(-Y), 1)
assert in_ell(Y) < 1 and in_ell(-Y) < 1
print(f"y = {Y.round(6)}  |y|_T = {gauge(Y):.6f}  |-y|_T = {gauge(-Y):.6f}")

ALT = ("A tilted ellipse P with centre 0. Three points on its boundary are the corners of a shaded triangle T that "
       "contains 0. The triangle -T, its mirror image in 0, is dashed. A point y and its mirror image -y lie on the "
       "boundary of both triangles.")


@figure("g26-plbd-contact", size=(3.4, 2.4), alt=ALT)
def contact(a):
    a.curve(np.array([ell(s) for s in np.linspace(0, 2 * math.pi, 145)]), color="ink", width=0.9)
    a.region(C, color="accent")
    a.polygon(C, color="accent", width=0.9)
    a.polygon(-C, color="muted", dash="dashed", width=0.7)
    for c in C:
        a.point(c, r=1.5, color="accent")
    a.point((0, 0), "0", pos="below", r=1.1, gap=2.5)
    a.point(Y, "y", pos=math.degrees(math.atan2(Y[1], Y[0])), gap=3)
    a.point(-Y, "-y", pos=math.degrees(math.atan2(-Y[1], -Y[0])), gap=3)
    a.label(ell(math.radians(130)), "P", pos=130, gap=4)
    a.label((C[0] + C[1] + C[2]) / 3 + np.array([0.12, 0.28]), "T", pos="center")
    a.label(-C[0] + np.array([0.0, 0.24]), "-T", pos="center")
