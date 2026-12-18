"""N10, Chapter 4, fig:sst-morse-smale. A gradient flow on the torus with four critical points.

The function V(x, y) = cos(2 pi x) + cos(2 pi y) on the torus R^2/Z^2 has the maximum (0, 0), the minimum (1/2, 1/2) and
the saddles (1/2, 0) and (0, 1/2). Its gradient flow x' = 2 pi sin(2 pi x), y' = 2 pi sin(2 pi y) is a product, with
tan(pi x(t)) = tan(pi x0) exp(4 pi^2 t), so its orbits are the curves tan(pi y) = k tan(pi x). The program checks that
the field is -grad V, that the critical points have the stated types from the Hessian, and that the curves are
tangent to the field. It draws the unstable manifolds of the saddles, x = 1/2 and y = 1/2 (accent), their stable
manifolds, the edges of the square (dashed), and grey orbits with arrows. No unstable manifold of a saddle meets the
stable manifold of the other saddle, so the flow is Morse-Smale (ex:sst-torus-gradient).
"""

import math

from mhb.figlib import figure, style

TP = 2 * math.pi


def V(x, y):
    return math.cos(TP * x) + math.cos(TP * y)


def field(x, y):
    return (TP * math.sin(TP * x), TP * math.sin(TP * y))


# the field is -grad V, by central differences
for i in range(1, 10):
    for j in range(1, 10):
        x, y = i / 10 + 0.013, j / 10 + 0.007
        gx = (V(x + 1e-6, y) - V(x - 1e-6, y)) / 2e-6
        gy = (V(x, y + 1e-6) - V(x, y - 1e-6)) / 2e-6
        u = field(x, y)
        assert abs(u[0] + gx) < 1e-5 and abs(u[1] + gy) < 1e-5
# the Hessian of V at the critical points is diagonal with entries -4 pi^2 cos(2 pi x), -4 pi^2 cos(2 pi y)
TYPES = {(0, 0): "max", (0.5, 0.5): "min", (0.5, 0): "saddle", (0, 0.5): "saddle"}
for (x, y), t in TYPES.items():
    assert field(x, y) == (0.0, 0.0) or max(abs(c) for c in field(x, y)) < 1e-12
    h = (-TP * TP * math.cos(TP * x), -TP * TP * math.cos(TP * y))
    kind = "max" if h[0] < 0 and h[1] < 0 else "min" if h[0] > 0 and h[1] > 0 else "saddle"
    assert kind == t


def orbit(k, qx, qy):
    """The orbit tan(pi y) = k tan(pi x) in the quarter [qx, qx + 1/2] x [qy, qy + 1/2] of the square."""
    pts = []
    for m in range(1, 200):
        x = qx + 0.5 * m / 200
        y = math.atan(k * math.tan(math.pi * x)) / math.pi
        y = y - math.floor(y)
        if qy <= y <= qy + 0.5:
            pts.append((x, y))
    return pts


KS = (0.25, 0.6, 1.0, 1.0 / 0.6, 4.0)
ORBITS = []
for qx in (0, 0.5):
    for qy in (0, 0.5):
        sign = 1 if (qx == qy) else -1
        for k in KS:
            o = orbit(sign * k, qx, qy)
            assert len(o) > 20
            ORBITS.append(o)
            # tangent to the field
            for p, q in zip(o[50:60], o[51:61]):
                u = field((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
                cross = u[0] * (q[1] - p[1]) - u[1] * (q[0] - p[0])
                assert abs(cross) < 2e-3 * math.hypot(*u) * math.hypot(q[0] - p[0], q[1] - p[1]) + 1e-9

ALT = ("The unit square, standing for the torus. The corners are one point, the maximum; the centre is the "
       "minimum; the midpoints of the edges are the two saddles. The vertical and horizontal centre lines, in the "
       "accent colour, run from the saddles to the minimum. The edges of the square, dashed, run from the maximum to "
       "the saddles. Grey curves with arrows run from the corners to the centre in each quarter of the square.")


@figure("n10-sst-morse-smale", size=(2.7, 2.7), alt=ALT)
def morse_smale(c):
    c.view(-0.08, 1.08, -0.08, 1.08)
    for o in ORBITS:
        c.path(o, color="muted", width=style.CONSTR)
        m = len(o) // 2
        if math.hypot(o[m + 1][0] - o[m][0], o[m + 1][1] - o[m][1]) > 1e-4:
            # the flow runs away from the corners, so point the arrow towards the centre (1/2, 1/2)
            p, q = o[m], o[m + 1]
            if math.hypot(q[0] - 0.5, q[1] - 0.5) > math.hypot(p[0] - 0.5, p[1] - 0.5):
                p, q = q, p
            c.arrow(p, (p[0] + 4 * (q[0] - p[0]), p[1] + 4 * (q[1] - p[1])), color="muted", width=style.CONSTR)
    for e in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))):
        c.segment(*e, color="ink", width=style.VECTOR, dash="dashed")
    c.segment((0.5, 0), (0.5, 1), color="accent", width=style.CURVE)
    c.segment((0, 0.5), (1, 0.5), color="accent", width=style.CURVE)
    for p in ((0, 0), (1, 0), (1, 1), (0, 1)):
        c.point(p, r=1.8, hollow=True)
    c.point((0.5, 0.5), r=1.8, color="accent")
    for p in ((0.5, 0), (0.5, 1), (0, 0.5), (1, 0.5)):
        c.point(p, r=1.6)
    c.label((0, 0), "\\max", pos="below left", size="footnotesize")
    c.label((0.5, 0.5), "\\min", pos="above right", size="footnotesize")
