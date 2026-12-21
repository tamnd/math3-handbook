"""C1, Chapter 11, fig:lmm-work. The work against the error for the Kepler problem over 10 periods, with the
eccentricities 0.2 (left) and 0.5 (right). The Adams PECE pairs of orders 2, 4 and 6 use fixed steps (100 to 1600
per period, and up to 3200 for order 2) and two evaluations of f per step; the Dormand-Prince pair uses step size
control with tol = 10^-5, ..., 10^-12. The error is the largest error at the computed points. The program checks
that with e = 0.2 the pair of order 6 reaches an error of 10^-8 with fewer evaluations than Dormand-Prince, and that
with e = 0.5 Dormand-Prince reaches an error of 10^-6 with fewer evaluations than each PECE pair."""

import math

import numpy as np

from _c1 import logaxes
from _lmm import fine_start, kepler, kepler_error, kepler_y0, pece
from _osm import dopri
from mhb.figlib import FULL, figure

T, P = 2 * math.pi, 10
DATA = {}
for e in (0.2, 0.5):
    y0 = kepler_y0(e)
    for p in (2, 4, 6):
        pts = []
        for N in ((200, 400, 800, 1600, 3200) if p == 2 else (100, 200, 400, 800, 1600)):
            h = T / N
            ys, _ = pece(p, kepler, 0, fine_start(kepler, 0, y0, h, p), h, N * P)
            pts.append((2 * N * P, kepler_error([i * h for i in range(N * P + 1)], ys, e)))
        DATA[e, f"PECE{p}"] = pts
    pts = []
    for tol in (1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-11, 1e-12):
        ts, ys, ev, rej = dopri(kepler, 0, P * T, y0, tol, 0.01)
        pts.append((ev, kepler_error(ts, ys, e)))
    DATA[e, "DoPri"] = pts


def work(pts, target):
    """The interpolated number of evaluations for the error target, on logarithmic scales."""
    for (w0, e0), (w1, e1) in zip(pts, pts[1:]):
        if e0 >= target >= e1:
            s = (math.log(target) - math.log(e0)) / (math.log(e1) - math.log(e0))
            return math.exp(math.log(w0) + s * (math.log(w1) - math.log(w0)))
    return math.inf


assert work(DATA[0.2, "PECE6"], 1e-8) < work(DATA[0.2, "DoPri"], 1e-8)
assert all(work(DATA[0.5, "DoPri"], 1e-6) < work(DATA[0.5, f"PECE{p}"], 1e-6) for p in (2, 4, 6))

ALT = ("Two panels of the error against the number of evaluations of f, both on scales of powers of ten, the "
       "evaluations from 10^3 to 10^5 and the error from 10^-12 to 10. Left, e = 0.2: the PECE pair of order 6 has "
       "the steepest line and lies below the Dormand-Prince line, by about a factor 30 at 8000 evaluations; the "
       "order 4 pair is near Dormand-Prince and the order 2 pair far above. Right, e = 0.5: all PECE lines move up "
       "and to the right, Dormand-Prince is now the lowest line, and the order 6 pair comes close to it only "
       "for errors below 10^-6.")


@figure("c1-lmm-work", size=(FULL, 2.6), panels=2, cols=2, aspect="auto", alt=ALT)
def plot(a, b):
    for c, e in ((a, 0.2), (b, 0.5)):
        logaxes(c, 3, 5, -12, 1, xlabel="\\text{evaluations}", ylabel="\\text{error}", yticks=[-12, -8, -4, 0],
                over=0.05)
        for i, name in enumerate(("PECE2", "PECE4", "PECE6", "DoPri")):
            pts = [(math.log10(w), math.log10(x)) for w, x in DATA[e, name] if 1e3 <= w <= 1e5]
            col = f"series{i + 1}"
            c.polyline(pts, color=col, width=1.0)
            for q in pts:
                c.point(q, r=0.9, color=col)
            if e == 0.2:
                pos = {"PECE2": "above", "PECE4": "right", "PECE6": "right", "DoPri": "right"}[name]
                c.label(pts[-1], f"\\text{{{name}}}", pos=pos, size="footnotesize", color=col, gap=3,
                        halo=name == "PECE2")
        c.caption = f"eccentricity {e}"
