"""C8, Chapter 8, fig:cano-angular. The brackets of the components of the angular momentum.

(a) The cyclic rule {M_1, M_2} = M_3. (b) The sphere |M|^2 = 46 with M = (6, -3, 1), and the circle on which the flow of
M_3 moves M. The program asserts M = q x p for the point of ex:cano-angular-point, the brackets from the gradients,
and that the rate is e_3 x M = (3, 6, 0).
"""

import math

import numpy as np

from mhb.figlib import figure, style

q, p = np.array([1.0, 2, 0]), np.array([0.0, 1, 3])
M = np.cross(q, p)
E = np.eye(3)
assert np.allclose(M, (6, -3, 1)) and abs(M @ M - 46) < 1e-12


def bracket(a, b):
    """{a.M, b.M} from the gradients p x a in q and a x q in p."""
    return np.cross(p, a) @ np.cross(b, q) - np.cross(a, q) @ np.cross(p, b)


for i in range(3):
    assert abs(bracket(E[i], E[(i + 1) % 3]) - M[(i + 2) % 3]) < 1e-12
RATE = np.array([bracket(E[i], E[2]) for i in range(3)])
assert np.allclose(RATE, np.cross(E[2], M)) and np.allclose(RATE, (3, 6, 0))
AZ, EL = math.radians(-52), math.radians(24)
EYE = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])


def view(v):
    x, y, z = v
    return (-math.sin(AZ) * x + math.cos(AZ) * y,
            -math.sin(EL) * (math.cos(AZ) * x + math.sin(AZ) * y) + math.cos(EL) * z)


ALT = ("Left: the letters M1, M2 and M3 at the corners of a triangle, with arrows around it from 1 to 2 to 3 and back to "
       "1. Right: a sphere with a vertical axis, a horizontal circle a little above its middle, a vector M from the "
       "center to a point of the circle, and an arrow along the circle that turns counterclockwise as seen from above.")


@figure("c8-cano-angular", size=(5.0, 2.5), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def angular(a, b):
    a.view(-1.5, 1.5, -1.25, 1.55)
    at = [math.radians(90 - 120 * k) for k in range(3)]
    for k, t in enumerate(at):
        a.label((math.cos(t), math.sin(t)), f"M_{k + 1}", pos="center")
        a.path([(math.cos(t - s), math.sin(t - s)) for s in np.linspace(0.38, 2 * math.pi / 3 - 0.38, 40)],
               color="accent", width=style.CURVE, arrow="->")
    R = math.sqrt(46)
    b.view(-8.0, 8.6, -7.4, 10.0)
    b.circle((0, 0), R, color="muted", width=style.VECTOR)
    rho = math.hypot(M[0], M[1])
    ring = [np.array([rho * math.cos(t), rho * math.sin(t), M[2]]) for t in np.linspace(0, 2 * math.pi, 361)]
    front = [v @ EYE > 0 for v in ring]
    k0 = next(k for k in range(360) if front[k] and not front[k - 1]) if not front[0] else \
        next(k for k in range(360) if front[k] and not front[k - 1])
    order = [ring[(k0 + j) % 360] for j in range(360)]
    vis = [v for v in order if v @ EYE > 0]
    hid = [v for v in order if v @ EYE <= 0]
    b.path([view(v) for v in vis], color="accent", width=style.CURVE)
    b.path([view(v) for v in hid], color="accent", width=style.VECTOR, dash="dashed")
    b.segment(view((0, 0, 0)), view((0, 0, R)), color="muted", width=style.CTRL, dash="dashed")
    b.arrow(view((0, 0, R)), view((0, 0, R + 2.6)), color="ink", width=style.VECTOR)
    b.label(view((0, 0, R + 2.6)), r"\mathbf{e}_3", pos="right", gap=3)
    b.arrow(view((0, 0, 0)), view(M), color="ink", width=style.CURVE)
    b.label(view(0.5 * M), r"\mathbf{M}", pos="above right", gap=2)
    b.arrow(view(M), view(M + 0.75 * RATE), color="ink", width=style.VECTOR)
    b.label(view(M + 0.75 * RATE), r"\mathbf{e}_3 \times \mathbf{M}", pos="above right", gap=2, halo=True)
    b.point(view((0, 0, 0)), r=1.5)
