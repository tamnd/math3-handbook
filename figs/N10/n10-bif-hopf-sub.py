"""N10, Chapter 5, fig:bif-hopf-sub. The subcritical Hopf bifurcation r' = mu r + r^3 - r^5, theta' = 1.

The periodic orbits have r^2 = (1 +- sqrt(1 + 4 mu))/2 (eq:bif-subcritical-model). For mu = -0.15 these are the
radii 0.4287 (repelling) and 0.9035 (attracting), which the program checks against the sign of the derivative
2 r^2 (1 - 2 r^2) (exr:bif-subcritical-radii). It integrates the radial equation with the Runge-Kutta method from
r = 0.40 and r = 0.46 and checks that the first solution goes to 0 and the second to 0.9035. Panel (b) draws the two
branches of radii, which meet at the fold mu = -1/4, r = 1/sqrt 2, and the hysteresis loop.
"""

import math

from mhb.figlib import FULL, figure, style

MU = -0.15


def radii(mu):
    s = math.sqrt(max(0.0, 1 + 4 * mu))
    return math.sqrt(max(0.0, (1 - s) / 2)), math.sqrt((1 + s) / 2)


R1, R2 = radii(MU)
assert abs(R1 - 0.4287) < 5e-5 and abs(R2 - 0.9035) < 5e-5
for r in (R1, R2):
    assert abs(MU * r + r ** 3 - r ** 5) < 1e-14
assert 2 * R1 ** 2 * (1 - 2 * R1 ** 2) > 0 > 2 * R2 ** 2 * (1 - 2 * R2 ** 2)
assert abs(radii(-0.25)[0] - 1 / math.sqrt(2)) < 1e-12


def solve(r0, h=0.02, n=2500):
    """RK4 for r' = g(r), theta' = 1; returns the points (r cos t, r sin t) and the final r."""
    g = lambda r: MU * r + r ** 3 - r ** 5
    r, out = r0, []
    for k in range(n + 1):
        out.append((r * math.cos(k * h), r * math.sin(k * h)))
        k1 = g(r)
        k2 = g(r + h / 2 * k1)
        k3 = g(r + h / 2 * k2)
        k4 = g(r + h * k3)
        r += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return out, r


INNER, r_in = solve(0.40)
OUTER, r_out = solve(0.46)
assert r_in < 1e-3 and abs(r_out - R2) < 1e-6


def circle(r, n=200):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]


ALT = ("Two panels. (a) A dot at the origin, a dashed circle of radius 0.43 and a solid circle of radius 0.90. One "
       "spiral starts a little inside the dashed circle and winds into the origin; another starts a little outside and "
       "winds out to the solid circle. (b) Radii against mu: the axis r = 0 solid for mu < 0 and dashed for mu > 0, "
       "a dashed branch rising from the origin to the left to a fold at mu = -1/4, and a solid branch from the fold "
       "to the right. Arrows show a jump up at mu = 0 and a jump down at mu = -1/4.")


@figure("n10-bif-hopf-sub", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def hopf_sub(a, b):
    a.aspect = "equal"
    R = 1.05
    a.view(-R - 0.05, R + 0.2, -R - 0.05, R + 0.2)
    a.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="", over=0.1)
    a.path(INNER[::2], color="muted", width=style.VECTOR)
    a.path(OUTER[:1200:2], color="muted", width=style.VECTOR)
    a.path(circle(R1), color="ink", width=style.VECTOR, dash="dashed")
    a.path(circle(R2), color="accent", width=style.CURVE)
    a.point((0, 0), r=1.6)
    a.caption = r"$\mu = -0.15$"
    M0, M1 = -0.4, 0.3
    b.view(M0 - 0.03, M1 + 0.08, -0.08, 1.25)
    b.axes(M0, M1, 0, 1.12, xlabel=r"\mu", ylabel="r", xticks=(-0.25,), yticks=(0.5, 1), yticklabels=("0.5", ""),
           zero="", over=0.04, origin=(0, 0))
    b.path([(M0, 0), (0, 0)], color="accent", width=style.CURVE)
    b.path([(0, 0), (M1, 0)], color="ink", width=style.VECTOR, dash="dashed")
    b.path([(m, radii(m)[0]) for m in (-0.25 + 0.25 * k / 200 for k in range(201))], color="ink",
           width=style.VECTOR, dash="dashed")
    b.path([(m, radii(m)[1]) for m in (-0.25 + (M1 + 0.25) * k / 200 for k in range(201))], color="accent",
           width=style.CURVE)
    b.point((-0.25, 1 / math.sqrt(2)), r=1.6, hollow=True)
    b.arrow((0.02, 0.06), (0.02, 0.95), color="muted", width=style.CONSTR)
    b.arrow((-0.27, 0.66), (-0.27, 0.05), color="muted", width=style.CONSTR)
    b.arrow((-0.04, 1.06), (-0.19, 0.94), color="muted", width=style.CONSTR)
    b.arrow((-0.22, 0.05), (-0.04, 0.05), color="muted", width=style.CONSTR)
    b.caption = "radii and hysteresis"
