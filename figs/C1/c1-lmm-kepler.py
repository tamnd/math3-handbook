"""C1, Chapter 11, fig:lmm-kepler. The Kepler problem q'' = -q / |q|^3 with eccentricity 0.5 (period 2 pi) over 10
periods. Left: the orbit computed by the Adams-Bashforth method of order 4 with 100 steps per period, against the
exact ellipse. Right: the largest error in each period for AB4 and for the PECE pair of order 4, with 200 and 400
steps per period. The starting values come from the classical Runge-Kutta method with 8 substeps, and the exact
solution from Kepler's equation. The program checks that the error of AB4 with 400 steps grows with each period,
and that PECE4 is at least 10 times more accurate than AB4 with 400 steps, and in the first period with 200
steps."""

import math

import numpy as np

from _c1 import logaxes
from _lmm import ab, fine_start, kepler, kepler_exact, kepler_y0, pece, run
from mhb.figlib import FULL, figure

E, T, P = 0.5, 2 * math.pi, 10
Y0 = kepler_y0(E)


def per_period(ys, N):
    h = T / N
    err = [float(np.max(np.abs(ys[i] - kepler_exact(i * h, E)))) for i in range(len(ys))]
    return [max(err[j * N:(j + 1) * N + 1]) for j in range(P)]


ORBIT = run(ab(4), kepler, 0, fine_start(kepler, 0, Y0, T / 100, 4), T / 100, 100 * P)
ERR = {}
for N in (200, 400):
    h = T / N
    ERR["AB4", N] = per_period(run(ab(4), kepler, 0, fine_start(kepler, 0, Y0, h, 4), h, N * P), N)
    ERR["PECE4", N] = per_period(pece(4, kepler, 0, fine_start(kepler, 0, Y0, h, 4), h, N * P)[0], N)
assert all(a < b for a, b in zip(ERR["AB4", 400], ERR["AB4", 400][1:]))
assert 10 * max(ERR["PECE4", 400]) < max(ERR["AB4", 400])
assert 10 * ERR["PECE4", 200][0] < ERR["AB4", 200][0]

ALT = ("Two panels. Left: the exact ellipse with eccentricity 0.5, from x = -1.5 to 0.5, drawn in grey, and the AB4 "
       "orbit with 100 steps per period, a black curve that winds around it ten times and drifts away from it, most "
       "near the far end of the ellipse. Right: the largest error in each of the 10 periods on a scale of powers of "
       "ten. AB4 with 200 steps per period rises from 0.04 to 0.14, and with 400 steps from 0.003 to 0.018. The "
       "PECE pair stays between 2 x 10^-3 and 7 x 10^-2 with 200 steps and between 10^-4 and 10^-3 with 400 steps.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-lmm-kepler", size=(FULL, 2.4), panels=2, cols=2, aspect="auto", alt=ALT)
def plot(a, b):
    halo_axes(a, -1.7, 0.7, -1.0, 1.0, xlabel="q_1", ylabel="q_2", xticks=[-1.5, -1, -0.5, 0.5], yticks=[-0.5, 0.5],
              origin=(0, 0), grid=False, over=0.05)
    ell = [kepler_exact(t, E)[:2] for t in np.linspace(0, T, 200)]
    a.polyline([tuple(p) for p in ell], color="muted", width=1.6)
    a.polyline([tuple(y[:2]) for y in ORBIT], color="ink", width=0.4)
    a.caption = "AB4, 100 steps per period"
    logaxes(b, 0.5, 10.5, -5, 0, xlabel="\\text{period}", ylabel="\\text{error}", xticks=[1, 5, 10], xlog=False,
            xticklabels=["1", "5", "10"], yticks=[-4, -2, 0], over=0.05)
    for i, (key, v) in enumerate(ERR.items()):
        col = f"series{i + 1}"
        pts = [(j + 1, math.log10(x)) for j, x in enumerate(v)]
        b.polyline(pts, color=col, width=1.0)
        b.label(pts[-1], f"\\text{{{key[0]}, {key[1]}}}", pos="above right" if i == 0 else "right", size="footnotesize",
                color=col, gap=3)
    b.caption = "largest error in each period"
