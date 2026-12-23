"""G8, Chapter 9, fig:rtop-sturm.

(a) The solution of f'' + Kf = 0, f(0) = 0, f'(0) = 1, for K(t) = 3/4 + (1/4) sin 3t, by the method of Runge and Kutta with the step 1/2000, and
the solutions sin t for K = 1 and sqrt(2) sin(t/sqrt(2)) for K = 1/2. (b) The quotients f'/f. The program checks the order of the functions and
the first zero 3.6446.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure

R = math.sqrt(2)
H = 1 / 2000


def K(t):
    return 0.75 + 0.25 * math.sin(3 * t)


def solve(end):
    y, out = np.array([0.0, 1.0]), [(0.0, 0.0, 1.0)]
    rate = lambda t, y: np.array([y[1], -K(t) * y[0]])
    for i in range(int(end / H)):
        t = i * H
        k1 = rate(t, y)
        k2 = rate(t + H / 2, y + H / 2 * k1)
        k3 = rate(t + H / 2, y + H / 2 * k2)
        k4 = rate(t + H, y + H * k3)
        y = y + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append((t + H, y[0], y[1]))
    return out


S = solve(4.4)
i = next(i for i in range(1, len(S)) if S[i][1] <= 0)
ZERO = S[i - 1][0] + H * S[i - 1][1] / (S[i - 1][1] - S[i][1])
assert abs(ZERO - 3.6446) < 5e-5 and math.pi < ZERO < R * math.pi
for t, f, df in S[1:]:
    if t < math.pi - 1e-3:
        assert math.sin(t) - 1e-12 <= f <= R * math.sin(t / R) + 1e-12
        assert 1 / math.tan(t) - 1e-9 <= df / f <= 1 / (R * math.tan(t / R)) + 1e-9
ALT = ("On the left three arches from 0. The lowest one ends at pi, the middle one a little later and the highest one last. On the right "
       "three falling curves that start together and move apart, in the same order.")


@figure("g8-rtop-sturm", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def picture(a, b):
    p = Plot(a, (0, 4.6), (0, 1.55), xlabel="t", W=3.0, H=2.1,
             xticks=[(math.pi, r"\pi"), (ZERO, "3.6446"), (R * math.pi, r"\sqrt2\,\pi")], yticks=[(1, "1")])
    p.f(math.sin, 0, math.pi, color="series1", width=1.0)
    p.f(lambda t: R * math.sin(t / R), 0, R * math.pi, color="series2", width=1.0)
    p.path([(t, f) for t, f, _ in S[::40] if t < ZERO] + [(ZERO, 0)], color="ink", width=1.7)
    p.label((1.2, math.sin(1.2)), "K=1", pos="below right", color="series1", gap=5)
    p.label((2.6, R * math.sin(2.6 / R)), r"K=\frac12", pos="above right", color="series2", gap=2)
    q = Plot(b, (0, 3.5), (-3.2, 3.2), xlabel="t", W=3.0, H=2.1, xticks=[(1, "1"), (2, "2"), (3, "3")],
             yticks=[(-2, "-2"), (0, "0"), (2, "2")])
    q.path([(0, 0), (3.5, 0)], color="muted", width=0.4, dash="dashed")
    lo, hi = 0.32, math.pi - 0.32
    q.f(lambda t: 1 / math.tan(t), lo, hi, color="series1", width=1.0)
    q.f(lambda t: 1 / (R * math.tan(t / R)), 0.32, 3.45, color="series2", width=1.0)
    q.path([(t, df / f) for t, f, df in S[::20] if 0.32 < t and f > 0 and df / f > -3.1], color="ink", width=1.7)
