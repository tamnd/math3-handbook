"""C1, Chapter 11, fig:lmm-adams-interpolant. The idea of the Adams-Bashforth method of order 3. The values
f_n, f_{n+1}, f_{n+2} of g(t) = f(t, y(t)) at t_n, t_{n+1}, t_{n+2} (here h = 1 and g(t) = 1 + 0.6 sin(1.3 t)) are
interpolated by a quadratic p, and p is integrated over [t_{n+2}, t_{n+3}]. The integral is
h (5 f_n - 16 f_{n+1} + 23 f_{n+2}) / 12. The program checks this against a direct integration of p and compares
it with the integral of g."""

import math

import numpy as np

from mhb.figlib import WIDE, figure, tint

g = lambda t: 1 + 0.6 * math.sin(1.3 * t)
F = [g(0), g(1), g(2)]
P = np.polyfit([0, 1, 2], F, 2)
AREA = (5 * F[0] - 16 * F[1] + 23 * F[2]) / 12
PI = np.polyint(P)
assert abs(AREA - (np.polyval(PI, 3) - np.polyval(PI, 2))) < 1e-12
EXACT = 1 + 0.6 * (math.cos(2.6) - math.cos(3.9)) / 1.3
assert abs(AREA - EXACT) < 0.2, (AREA, EXACT)

ALT = ("A plot over t from 0 to 3.2. A grey curve g rises from 1 to about 1.6 and falls below 0.6 near t = 3. Three "
       "dots mark g at t_n = 0, t_{n+1} = 1 and t_{n+2} = 2. An accent parabola p passes through the three dots and "
       "goes on past t = 2. The region under p between t_{n+2} and t_{n+3} is shaded; its area is the increment "
       "y_{n+3} - y_{n+2} of the Adams-Bashforth method.")


@figure("c1-lmm-adams-interpolant", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 3.3, 0, 1.9, xlabel="t", ylabel="", xticks=[0, 1, 2, 3], yticks=[0.5, 1, 1.5],
           xticklabels=["t_n", "t_{n+1}", "t_{n+2}", "t_{n+3}"], origin=(0, 0), zero="", over=0.05)
    ts = np.linspace(2, 3, 41)
    region = [(2, 0)] + [(t, float(np.polyval(P, t))) for t in ts] + [(3, 0)]
    c.polygon(region, fill=tint("accent", 0.8), color="accent", width=0.4)
    c.polyline([(t, g(t)) for t in np.linspace(0, 3.2, 81)], color="muted", width=0.9)
    c.polyline([(t, float(np.polyval(P, t))) for t in np.linspace(0, 3.08, 81)], color="accent", width=1.1)
    for j in range(3):
        c.point((j, F[j]), r=1.6)
        c.label((j, F[j]), f"f_{{n+{j}}}" if j else "f_n", pos="below right" if j == 0 else "above", size="footnotesize", gap=4)
    c.label((3.2, g(3.2)), "g", pos="right", size="footnotesize", color="muted", gap=3)
    c.label((2.5, float(np.polyval(P, 2.5))), "p", pos="above right", size="footnotesize", color="accent", gap=3,
            halo=True)
