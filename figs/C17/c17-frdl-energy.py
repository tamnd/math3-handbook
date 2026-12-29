"""C17, Chapter 4, fig:frdl-energy. The primal and the dual energy of the bar with a = 1 + x and h = 1.

(a) The solution u = ln(1 + x)/ln 2 - x of -((1 + x)u')' = 1 with u(0) = u(1) = 0, and the hat v with v(1/2) = 1/12.
(b) Along the segments from v to u and from sigma = 1/2 - x to sigma_bar = 1/ln 2 - 1 - x, the primal energy
E((1 - t)v + t u) falls and the dual energy D((1 - t)sigma + t sigma_bar) rises, both to E(u) at t = 1. The values
are drawn minus E(u) and times 1000. The program computes the energies by quadrature and checks the closed forms
E(u) = 1/(2 ln 2) - 3/4, E(v) = -1/48 and D(sigma) = -((9/4) ln 2 - 3/2)/2.
"""

import numpy as np

from mhb.figlib import FULL, figure

L2 = np.log(2.0)
N = 200000
XM = (np.arange(N) + 0.5) / N           # midpoints for the quadrature


def a(x):
    return 1 + x


def u(x):
    return np.log(1 + x) / L2 - x


def du(x):
    return 1 / ((1 + x) * L2) - 1


def v(x):
    return np.where(x <= 0.5, x, 1 - x) / 6


def dv(x):
    return np.where(x <= 0.5, 1.0, -1.0) / 6


def energy(w, dw):
    return np.mean(0.5 * a(XM) * dw(XM) ** 2 - w(XM))


def dual(s):
    return -0.5 * np.mean(s(XM) ** 2 / a(XM))


EU, EV = energy(u, du), energy(v, dv)
SIG = lambda x: 0.5 - x                  # noqa: E731
SBAR = lambda x: 1 / L2 - 1 - x          # noqa: E731
DS, DB = dual(SIG), dual(SBAR)
assert abs(EU - (1 / (2 * L2) - 0.75)) < 1e-9 and abs(EV + 1 / 48) < 1e-9
assert abs(DS + 0.5 * (2.25 * L2 - 1.5)) < 1e-9 and abs(DB - EU) < 1e-9
assert np.allclose(SBAR(XM), a(XM) * du(XM))            # sigma_bar = a u'
PGAP, DGAP = EV - EU, DB - DS
assert abs(PGAP - (35 / 48 - 1 / (2 * L2))) < 1e-9 and abs(DGAP - (1 / (2 * L2) + 1.125 * L2 - 1.5)) < 1e-9
assert abs(EV - DS - (1.125 * L2 - 37 / 48)) < 1e-9
for t in (0.0, 0.3, 0.7):                # the energies are quadratic along the segments
    w = lambda x, t=t: (1 - t) * v(x) + t * u(x)              # noqa: E731
    dw = lambda x, t=t: (1 - t) * dv(x) + t * du(x)           # noqa: E731
    s = lambda x, t=t: (1 - t) * SIG(x) + t * SBAR(x)         # noqa: E731
    assert abs(energy(w, dw) - EU - (1 - t) ** 2 * PGAP) < 1e-9
    assert abs(dual(s) - EU + (1 - t) ** 2 * DGAP) < 1e-9

ALT = ("Two panels. (a) On the interval from 0 to 1 a smooth bump of height about 0.086 with its top left of the "
       "middle, and a tent of height 1/12 with its top at 1/2. (b) Two parabolic arcs over t from 0 to 1: one "
       "starts at 7.8 and falls to 0, the other starts at -1.1 and rises to 0; they meet at t = 1.")


@figure("c17-frdl-energy", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def energy_fig(p, q):
    p.view(-0.12, 1.2, -0.15, 1.15)
    p.axes(0, 1.05, 0, 0.98, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5], yticklabels=["0.05"], over=0.1)
    p.function(lambda x: 10 * float(u(x)), 0, 1, n=300, color="accent")
    p.polyline([(0, 0), (0.5, 10 / 12), (1, 0)], color="ink", width=0.8)
    p.label((0.2, 10 * float(u(0.2))), "u", pos="above left", color="accent", size="footnotesize")
    p.label((0.7, 10 * float(v(0.7))), "v", pos="below left", size="footnotesize")
    p.caption = r"the solution $u$ and the hat $v$"
    q.view(-0.12, 1.2, -2.2, 9.6)
    q.axes(0, 1.08, -1.6, 8.8, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 4, 8], over=0.12)
    q.function(lambda t: 1000 * (1 - t) ** 2 * PGAP, 0, 1, n=200, color="accent")
    q.function(lambda t: -1000 * (1 - t) ** 2 * DGAP, 0, 1, n=200, color="ink")
    q.point((1, 0), r=1.5)
    q.label((0.25, 1000 * 0.5625 * PGAP), "E", pos="above right", size="footnotesize", color="accent")
    q.label((0.1, -1000 * 0.81 * DGAP), "D", pos="below", size="footnotesize")
    q.caption = r"$10^3 (E - E(u))$ and $10^3 (D - E(u))$"
