"""C8, Chapter 10, fig:larn-action-angle. Action-angle variables of the pendulum inside its separatrix.

H = p^2/2 - cos q. The levels have the actions I = k (8/pi)/6, k = 1..5; the energy for a given action is found by
bisection. On each level phi = 2 pi t/T from the point q = 0, p > 0. The program asserts I(1) = 8/pi, that the energy
stays constant along the runs, that each run closes after T = 4 K, and that the cells of each ring have equal areas.
"""

import math

import numpy as np
from larnkit import ellip_k, pendulum_action, rk4

from mhb.figlib import figure, style

TOP = 8 / math.pi
assert abs(pendulum_action(1.0, 4000) - TOP) < 1e-5


def energy(act):
    lo, hi = -1.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pendulum_action(mid) < act else (lo, mid)
    return (lo + hi) / 2


def orbit(e, n=240):
    """The points at the times k T/n, k = 0..n, with 8 Runge-Kutta steps between two of them."""
    T = 4 * ellip_k(math.sqrt((1 + e) / 2))
    z = rk4(lambda x: np.array([x[1], -math.sin(x[0])]), (0, math.sqrt(2 * (1 + e))), T / n / 8, 8 * n)[::8]
    assert np.abs(z[-1] - z[0]).max() < 1e-6
    assert max(abs(x[1] ** 2 / 2 - math.cos(x[0]) - e) for x in z) < 1e-7
    return z


ACTS = np.linspace(0, 5 * TOP / 6, 41)[1:]
RUNS = [orbit(energy(x)) for x in ACTS]
LEVELS = [RUNS[8 * k - 1] for k in range(1, 6)]
assert all(abs(ACTS[8 * k - 1] - k * TOP / 6) < 1e-12 for k in range(1, 6))


def cell(m, k):
    """The area of the cell m of 12 between the levels k and k + 1 (k >= 1)."""
    lo, hi = 8 * k - 1, 8 * k + 7
    j0, j1 = 20 * m, 20 * m + 20
    pts = [RUNS[i][j0] for i in range(lo, hi + 1)] + RUNS[hi][j0:j1 + 1] + \
        [RUNS[i][j1] for i in range(hi, lo - 1, -1)] + RUNS[lo][j0:j1 + 1][::-1]
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2


for k in range(1, 5):
    for m in range(12):
        assert abs(cell(m, k) - 2 * math.pi * TOP / 6 / 12) < 0.004

ALT = ("Left: the phase plane of the pendulum with five nested closed curves around the origin inside the dashed "
       "eye-shaped separatrix, and twelve curves from the origin that cut each ring into twelve cells. Right: a "
       "rectangle with phi across and I up, cut into cells by five horizontal and twelve vertical lines, with a "
       "dashed line at the top.")


@figure("c8-larn-action-angle", size=(5.3, 2.3), panels=2, share=False, ratios=(1.2, 1.0), aspect="auto", alt=ALT)
def variables(a, b):
    a.axes(-3.4, 3.4, -2.2, 2.2, xlabel="q", ylabel="p", xticks=(-math.pi, math.pi), xticklabels=("", ""),
           yticks=(), zero="")
    for x, tex in ((-math.pi, r"-\pi"), (math.pi, r"\pi")):
        a.label((x, -0.42), tex, pos="center")
    for m in range(12):
        a.path([(0, 0)] + [tuple(z[20 * m]) for z in RUNS], color="series2", width=style.VECTOR)
    for z in LEVELS:
        a.path([tuple(x) for x in z], color="series1", width=style.VECTOR)
    qs = np.linspace(-math.pi, math.pi, 201)
    for sg in (1, -1):
        a.path([(q, 2 * sg * math.cos(q / 2)) for q in qs], color="ink", width=style.VECTOR, dash="dashed")
    b.axes(0, 2 * math.pi * 1.04, 0, 2.85, xlabel=r"\varphi", ylabel="I", xticks=(math.pi, 2 * math.pi),
           xticklabels=(r"\pi", r"2\pi"), yticks=(TOP,), yticklabels=(r"8/\pi",), zero="0")
    for m in range(13):
        b.segment((m * math.pi / 6, 0), (m * math.pi / 6, 5 * TOP / 6), color="series2", width=style.VECTOR)
    for k in range(1, 6):
        b.segment((0, k * TOP / 6), (2 * math.pi, k * TOP / 6), color="series1", width=style.VECTOR)
    b.segment((0, TOP), (2 * math.pi, TOP), color="ink", width=style.VECTOR, dash="dashed")
