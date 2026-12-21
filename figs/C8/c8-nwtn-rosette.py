"""C8, Chapter 1, fig:nwtn-rosette. An orbit that does not close, beside the closed Kepler orbit.

(a) A unit mass in U(r) = -1/r - 0.05/r^2 starts at (1, 0) with the velocity (0, 1.2), so M = 1.2. With u = 1/r the
orbit equation is u'' + g^2 u = 1/M^2, g^2 = 1 - 0.1/M^2 = 0.930556, so u = (1/(g M)^2)(1 + 0.34 cos(g theta)) and r
runs between 1 and 67/33. The perihelion turns by 2 pi/g - 2 pi = 0.230229 in each radial period. The program
integrates by the classical Runge-Kutta method, asserts that r agrees with the formula to 1e-6 along the unwrapped
angle and that the energy stays -0.33 to 1e-9. (b) The running Kepler orbit, which closes after one period.
"""

import math

import numpy as np
from nwtnkit import V0, X0, central, conic, period, rk4

from mhb.figlib import figure, style

C = -0.05
M = 1.2
G2 = 1 + 2 * C / M ** 2
G = math.sqrt(G2)
UC = 1 / (M * M * G2)
EPS = 1 / UC - 1
assert abs(G2 - 0.930556) < 5e-7 and abs(EPS - 0.34) < 1e-12 and abs(1 / (UC * (1 - EPS)) - 67 / 33) < 1e-12
ADV = 2 * math.pi / G - 2 * math.pi
assert abs(ADV - 0.230229) < 5e-7
TEND = 70.0
PATH = rk4(central(C), [*X0, *V0], TEND, 28000)
R = np.hypot(PATH[:, 0], PATH[:, 1])
TH = np.unwrap(np.arctan2(PATH[:, 1], PATH[:, 0]))
assert np.max(np.abs(R - 1 / (UC * (1 + EPS * np.cos(G * TH))))) < 1e-6
EN = (PATH[:, 2] ** 2 + PATH[:, 3] ** 2) / 2 - 1 / R + C / R ** 2
assert np.max(np.abs(EN + 0.33)) < 1e-9
KEP = rk4(central(), [*X0, *V0], period(25 / 14), 4000)
assert math.hypot(KEP[-1, 0] - 1, KEP[-1, 1]) < 1e-6

ALT = ("Two panels. On the left a curve winds round a dot at the center many times between two circles, like the "
       "petals of a rose; its loops never repeat, since the nearest point turns a little in each loop. On the right "
       "the running Kepler ellipse, drawn once, closes on itself.")


@figure("c8-nwtn-rosette", size=(5.3, 2.5), panels=2, alt=ALT)
def rosette(a, b):
    a.path([(float(x), float(y)) for x, y in PATH[::10, :2]], color="accent", width=style.VECTOR)
    a.point((0, 0), color="ink", r=1.8)
    a.label((0, 2.1), r"U = -1/r - 0.05/r^2", pos="above", size="footnotesize")
    th = np.linspace(-math.pi, math.pi, 721)
    b.curve([tuple(q) for q in conic(1.44, 0.44, th)])
    b.point((0, 0), color="ink", r=1.8)
    b.label((-0.79, 1.7), r"U = -1/r", pos="above", size="footnotesize")
