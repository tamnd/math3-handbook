"""C8, Chapter 9, fig:hjac-delaunay. The mean anomaly and the angle at the center over two periods.

The states come from a Runge-Kutta solution of the running orbit, and l = u - e sin u from step 5 of
alg:hjac-delaunay. The program asserts that l is a line of the slope 0.419066, and that both angles grow by 4 pi.
"""

import math

import numpy as np
from nwtnkit import V0, X0, central, period, rk4

from mhb.figlib import figure, style

A = 25 / 14
T = period(A)
N = 12000
RUN = rk4(central(), [*X0, *V0], 2 * T, N)
TS = np.linspace(0, 2 * T, N + 1)
R = np.hypot(RUN[:, 0], RUN[:, 1])
EC, ES = 1 - R / A, (RUN[:, 0] * RUN[:, 2] + RUN[:, 1] * RUN[:, 3]) / math.sqrt(A)
L = np.unwrap(np.arctan2(ES, EC)) - ES
F = np.unwrap(np.arctan2(RUN[:, 1], RUN[:, 0]))
SLOPE = np.polyfit(TS, L, 1)[0]
assert abs(SLOPE - 0.419066) < 5e-7 and np.max(np.abs(L - SLOPE * TS)) < 1e-6
assert abs(L[-1] - 4 * math.pi) < 1e-6 and abs(F[-1] - 4 * math.pi) < 1e-6

ALT = ("A straight line rises from 0 to 4 pi over two periods. A dashed curve starts and ends with it and crosses it at "
       "each half period; it is above the line in the first half of each period and below it in the second half.")


@figure("c8-hjac-delaunay", size=(4.5, 2.5), aspect="auto", alt=ALT)
def delaunay(c):
    c.axes(0, 2 * T + 2, 0, 14, xlabel="t", ylabel=r"\text{angle}", xticks=(T, 2 * T), xticklabels=("T", "2T"),
           yticks=(2 * math.pi, 4 * math.pi), yticklabels=(r"2\pi", r"4\pi"), zero="0")
    c.path([(float(t), float(f)) for t, f in zip(TS[::60], F[::60])], color="ink", width=style.VECTOR, dash="dashed")
    c.curve([(0, 0), (2 * T, float(L[-1]))])
    i = int(0.33 * N / 2)
    c.label((float(TS[i]), float(F[i])), "f", pos="above left", size="footnotesize")
    c.label((float(TS[i]), float(L[i])), r"\ell", pos="below right", size="footnotesize", gap=3)
