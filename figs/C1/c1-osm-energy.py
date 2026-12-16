"""C1, Chapter 10, fig:osm-energy. The harmonic oscillator y1' = y2, y2' = -y1 from (1, 0), with 100 steps per period
(h = 2 pi / 100) for 1,000 periods. For Euler's method, the classical Runge-Kutta method, the trapezoidal method and
the symplectic Euler method the program records the largest relative error |E_n / E_0 - 1| of the energy
E = (y1^2 + y2^2)/2 over each period. It checks that Euler's energy passes 10 within 10 periods, that the RK4 error
grows in proportion to the number of periods (between 8e-8 and 9e-8 per period), that the trapezoidal error stays
below 1e-13, and that the symplectic Euler error stays between 0.03 and 0.035 in every period."""

import math

import numpy as np

from _c1 import logaxes
from _osm import euler, josc, osc, rk4, symplectic_euler, trapezoid
from mhb.figlib import WIDE, figure

M, P = 100, 1000
H = 2 * math.pi / M
ERR = {}
for name, step in (("euler", euler), ("rk4", rk4), ("trapezoid", trapezoid(josc))):
    y, out, m = np.array([1.0, 0.0]), [], 0.0
    for k in range(M * P):
        y = step(osc, k * H, y, H)
        m = max(m, abs(y[0] ** 2 + y[1] ** 2 - 1))
        if (k + 1) % M == 0:
            out.append(m)
            m = 0.0
            if name == "euler" and out[-1] > 1e3:
                break
    ERR[name] = out
q, p, out, m = np.array([1.0]), np.array([0.0]), [], 0.0
for k in range(M * P):
    q, p = symplectic_euler(lambda q: -q, q, p, H)
    m = max(m, abs(q[0] ** 2 + p[0] ** 2 - 1))
    if (k + 1) % M == 0:
        out.append(m)
        m = 0.0
ERR["symplectic"] = out
assert ERR["euler"][9] > 10, ERR["euler"][9]
assert all(8e-8 < e / (j + 1) < 9e-8 for j, e in enumerate(ERR["rk4"])), ERR["rk4"][:3]
assert max(ERR["trapezoid"]) < 1e-13 and all(0.03 < e < 0.035 for e in ERR["symplectic"]), max(ERR["trapezoid"])

ALT = ("A plot of the relative energy error against the number of periods from 1 to 1,000, both on scales of powers "
       "of ten, the error from 10^-16 to 10^3. Euler's method starts at 0.5 after one period and leaves the top of "
       "the plot within 20 periods. The classical Runge-Kutta method rises along a straight line of slope 1, from "
       "8.5 x 10^-8 to 8.5 x 10^-5: its error grows in proportion to time. The symplectic Euler method is a flat line "
       "at 0.032 for all 1,000 periods. The trapezoidal method stays at the level of rounding, between 10^-16 and "
       "10^-14.")


@figure("c1-osm-energy", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, 3, -16, 3, xlabel="\\text{periods}", ylabel="\\text{energy error}", xticks=[0, 1, 2, 3],
            yticks=[-16, -12, -8, -4, 0], over=0.08)
    labels = {"euler": ("\\text{Euler}", 12, "below right"), "rk4": ("\\text{RK4}", 300, "above left"),
              "symplectic": ("\\text{symplectic Euler}", 300, "above"),
              "trapezoid": ("\\text{trapezoidal}", 300, "above")}
    for i, name in enumerate(("euler", "rk4", "trapezoid", "symplectic")):
        col = f"series{i + 1}"
        pts = [(math.log10(j + 1), math.log10(max(e, 1e-16))) for j, e in enumerate(ERR[name]) if e < 1e3]
        c.polyline(pts, color=col, width=0.9)
        lab, j, pos = labels[name]
        c.label((math.log10(j + 1), math.log10(max(ERR[name][j], 1e-16))), lab, pos=pos, size="footnotesize",
                color=col, gap=3 if name != "trapezoid" else 9)
