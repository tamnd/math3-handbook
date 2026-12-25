"""N10, Chapter 5, fig:bif-snic. The saddle-node on an invariant circle, r' = r(1 - r^2), theta' = mu - sin(theta).

For mu = 0.95 the circle r = 1 carries the node at theta = arcsin(0.95) (where -cos(theta) < 0) and the saddle at
pi - arcsin(0.95). The program integrates the system in (r, theta) with the Runge-Kutta method and checks that the
solutions from r = 0.15 and r = 1.6 tend to the node. For mu > 1 it measures the period of eq:bif-snic, the time for
theta to grow by 2 pi, with the Runge-Kutta method of step 0.001, and checks it against 2 pi / sqrt(mu^2 - 1)
(prop:bif-snic-period) to 1e-6, including 3.628 at mu = 2 (chk:bif-global). It checks that T sqrt(mu - 1) tends to
sqrt(2) pi.
"""

import math

from mhb.figlib import FULL, figure, style

MU = 0.95
NODE, SADDLE = math.asin(MU), math.pi - math.asin(MU)
assert -math.cos(NODE) < 0 < -math.cos(SADDLE)


def polar(r, t, mu, h, n):
    F = lambda r, t: (r * (1 - r * r), mu - math.sin(t))
    out = [(r, t)]
    for _ in range(n):
        k1 = F(r, t)
        k2 = F(r + h / 2 * k1[0], t + h / 2 * k1[1])
        k3 = F(r + h / 2 * k2[0], t + h / 2 * k2[1])
        k4 = F(r + h * k3[0], t + h * k3[1])
        r += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        t += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        out.append((r, t))
    return out


SOLS = [polar(0.15, -1.2, MU, 0.01, 3000), polar(1.6, 2.6, MU, 0.01, 3000), polar(1.5, -2.2, MU, 0.01, 3000)]
for s in SOLS:
    r, t = s[-1]
    assert abs(r - 1) < 1e-6 and abs((t - NODE + math.pi) % (2 * math.pi) - math.pi) < 1e-3


def period(mu, h=0.001):
    t, th = 0.0, 0.0
    f = lambda th: mu - math.sin(th)
    while True:
        k1 = f(th)
        k2 = f(th + h / 2 * k1)
        k3 = f(th + h / 2 * k2)
        k4 = f(th + h * k3)
        nth = th + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if nth >= 2 * math.pi:
            return t + h * (2 * math.pi - th) / (nth - th)
        t, th = t + h, nth


def exact(mu):
    return 2 * math.pi / math.sqrt(mu * mu - 1)


DOTS = (1.05, 1.1, 1.2, 1.3, 1.5, 1.75, 2.0)
TS = [period(m) for m in DOTS]
for m, T in zip(DOTS, TS):
    assert abs(T - exact(m)) < 1e-6 * exact(m) + 1e-6
assert abs(exact(2) - 3.628) < 5e-4
assert abs(exact(1 + 1e-8) * math.sqrt(1e-8) - math.sqrt(2) * math.pi) < 1e-6
TMAX = 24.0

ALT = ("Two panels. (a) The unit circle with a solid dot at about 72 degrees and a hollow dot at about 108 degrees, "
       "and three solutions, one from near the centre and two from outside, all ending at the solid dot. (b) The "
       "period against mu from 1 to 2: a curve falling from above the picture towards 3.6, a dashed asymptote that "
       "cannot be told from it near mu = 1 and lies a little above it farther to the right, and dots on the curve.")


@figure("n10-bif-snic", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def snic(a, b):
    a.aspect = "equal"
    R = 1.65
    a.view(-R - 0.05, R + 0.2, -R - 0.05, R + 0.2)
    a.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="", over=0.12)
    a.path([(math.cos(2 * math.pi * k / 200), math.sin(2 * math.pi * k / 200)) for k in range(201)],
           color="accent", width=style.CURVE)
    for s in SOLS:
        a.path([(r * math.cos(t), r * math.sin(t)) for r, t in s[::6]], color="muted", width=style.VECTOR)
    a.point((math.cos(NODE), math.sin(NODE)), r=1.8)
    a.point((math.cos(SADDLE), math.sin(SADDLE)), r=1.8, hollow=True)
    a.point((0, 0), r=1.4, hollow=True)
    a.caption = r"$\mu = 0.95$"
    b.view(0.96, 2.12, -1.5, TMAX + 3)
    b.axes(1.0, 2.0, 0, TMAX, xlabel=r"\mu", ylabel="T", xticks=(1, 1.5, 2), yticks=(10, 20), origin=(1.0, 0),
           zero="", over=0.05)
    m0 = math.sqrt(1 + (2 * math.pi / TMAX) ** 2)
    b.path([(m, exact(m)) for m in (m0 + (2 - m0) * k / 300 for k in range(301))], color="accent", width=style.CURVE)
    m1 = 1 + 2 * math.pi ** 2 / TMAX ** 2
    b.path([(m, math.sqrt(2) * math.pi / math.sqrt(m - 1)) for m in (m1 + (2 - m1) * k / 300 for k in range(301))],
           color="ink", width=style.VECTOR, dash="dashed")
    for m, T in zip(DOTS, TS):
        b.point((m, T), r=1.5)
    b.caption = "period"
