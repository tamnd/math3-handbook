"""N10, Chapter 5, fig:bif-hopf-super. The supercritical Hopf bifurcation of the van der Pol equation.

The system x' = y, y' = -x + (mu - x^2) y has a = -1/8 at mu = 0 (ex:bif-van-der-pol), so thm:bif-hopf predicts an
attracting periodic orbit of radius about 2 sqrt(mu). The program integrates with the Runge-Kutta method of step
0.01. It checks that for mu = -0.1 the solution from (1, 0) decays at about the rate e^{-0.05 t}, that for mu = 0.2 the periodic
orbit crosses the positive x-axis at 0.8946, within 0.0003 of 2 sqrt(0.2) = 0.8944, and that the solutions from
(0.1, 0) and (1.6, 0) approach it. For the amplitude panel it measures the largest x on the periodic orbit for
mu = 0.05, 0.1, ..., 0.5 and checks it against 2 sqrt(mu) to within 1.5 per cent.
"""

import math

from mhb.figlib import FULL, figure, style

from n10bif import down_crossings, rk4

H = 0.01


def vdp(mu):
    return lambda p: (p[1], -p[0] + (mu - p[0] ** 2) * p[1])


A = rk4(vdp(-0.1), (1.0, 0.0), H, 6000)
r_end = math.hypot(*A[-1])
assert r_end < 0.1 and abs(math.log(r_end) / 60 + 0.05) < 0.02

IN = rk4(vdp(0.2), (0.1, 0.0), H, 6000)
OUT = rk4(vdp(0.2), (1.6, 0.0), H, 6000)
CYC = rk4(vdp(0.2), IN[-1], H, 30000)[-700:]
X_CYC = down_crossings(CYC)[-1]
assert abs(X_CYC - 0.8946) < 5e-5 and abs(X_CYC - 2 * math.sqrt(0.2)) < 3e-4
assert abs(down_crossings(OUT)[-1] - X_CYC) < 1e-3 and abs(down_crossings(IN)[-1] - X_CYC) < 1e-3

MUS = [0.05 * k for k in range(1, 11)]
AMP = []
for mu in MUS:
    pts = rk4(vdp(mu), (2 * math.sqrt(mu), 0.0), H, 40000)
    amp = max(p[0] for p in pts[-1000:])
    assert abs(amp / (2 * math.sqrt(mu)) - 1) < 0.015
    AMP.append(amp)

ALT = ("Three panels. (a) A spiral from (1, 0) winding into the origin. (b) Two spirals, one from near the origin "
       "winding out and one from (1.6, 0) winding in, both approaching a closed curve drawn in the accent colour, "
       "close to a circle of radius 0.89. (c) Dots of the amplitude against mu from 0.05 to 0.5, lying on the curve "
       "2 times the square root of mu.")


def phase(c, R):
    c.view(-R - 0.05, R + 0.25, -R - 0.05, R + 0.25)
    c.axes(-R, R, -R, R, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="", over=0.12)


@figure("n10-bif-hopf-super", size=(FULL, 2.2), panels=3, share=False, aspect="auto", alt=ALT)
def hopf_super(a, b, c):
    a.aspect = b.aspect = "equal"
    phase(a, 1.2)
    a.path(A[::3], color="ink", width=style.VECTOR)
    a.point((0, 0), r=1.6)
    a.point((1, 0), r=1.4, color="muted")
    a.caption = r"$\mu = -0.1$"
    phase(b, 1.7)
    b.path(IN[:4000:3], color="muted", width=style.VECTOR)
    b.path(OUT[:2000:3], color="muted", width=style.VECTOR)
    b.path(CYC[::3], color="accent", width=style.CURVE)
    b.point((0, 0), r=1.6, hollow=True)
    b.caption = r"$\mu = 0.2$"
    c.view(-0.03, 0.6, -0.1, 1.65)
    c.axes(0, 0.52, 0, 1.5, xlabel=r"\mu", ylabel="", xticks=(0.25, 0.5), yticks=(0.5, 1), over=0.05)
    c.path([(m, 2 * math.sqrt(m)) for m in (0.52 * k / 200 for k in range(201))], color="accent", width=style.CURVE)
    for m, v in zip(MUS, AMP):
        c.point((m, v), r=1.5)
    c.caption = "amplitude"
