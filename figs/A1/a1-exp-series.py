"""A1, Chapter 9, fig:exp-series. The partial sums of the series of e^{tJ}, applied to (1, 0).

J = [[0, -1], [1, 0]] has J^2 = -I, so S_N(t) x0 = (sum of the even terms of cos t up to N, sum of the odd terms of
sin t up to N), the Taylor polynomials of cos and sin. The curves are drawn for 0 <= t <= 2 pi and N = 2, 4, 8, 16,
with the unit circle e^{tJ} x0 in the accent. The method: the program sums the matrix series term by term, checks
it against the Taylor polynomials, and asserts that S_16 stays within 0.01 of the circle for t <= 5.4 but not at
t = 2 pi, and that S_8 leaves it (by more than 0.05) before t = 4.
"""

import math

import numpy as np

from mhb.figlib import figure, style

J = np.array([[0.0, -1.0], [1.0, 0.0]])
X0 = np.array([1.0, 0.0])
NS = (2, 4, 8, 16)
TS = np.linspace(0, 2 * math.pi, 400)


def partial(N, t):
    S, T = np.eye(2), np.eye(2)
    for k in range(1, N + 1):
        T = T @ (t * J) / k
        S = S + T
    return S @ X0


def taylor(N, t):
    c = sum((-1) ** (k // 2) * t ** k / math.factorial(k) for k in range(0, N + 1, 2))
    s = sum((-1) ** (k // 2) * t ** k / math.factorial(k) for k in range(1, N + 1, 2))
    return np.array([c, s])


CURVES = {N: np.array([partial(N, t) for t in TS]) for N in NS}
for N in NS:
    assert np.allclose(CURVES[N][::40], [taylor(N, t) for t in TS[::40]])


def gap(N, t):
    return float(np.linalg.norm(partial(N, t) - np.array([math.cos(t), math.sin(t)])))


assert max(gap(16, t) for t in TS if t <= 5.4) < 0.01 and gap(16, 2 * math.pi) > 0.05
assert min(t for t in TS if gap(8, t) > 0.05) < 4.0
R = 1.6
COLORS = {2: "muted", 4: "muted", 8: "ink", 16: "ink"}
SPOT = {2: (-0.6, 1.45), 4: (-0.12, -0.6), 8: (-1.05, -1.3), 16: (1.3, -0.3)}
ALT = ("A unit circle and four curves that start at the point (1, 0) and follow the circle counterclockwise. The "
       "first curve leaves the circle after about an eighth of a turn; each later curve follows it longer, the last "
       "one almost all the way round.")


@figure("a1-exp-series", size=(3.0, 3.0), alt=ALT)
def exp_series(c):
    c.view(-R, R, -R, R)
    c.segment((-R, 0), (R, 0), color="light", width=style.GRID)
    c.segment((0, -R), (0, R), color="light", width=style.GRID)
    for N in NS:
        c.path([tuple(p) for p in CURVES[N]], color=COLORS[N], width=style.VECTOR)
        c.label(SPOT[N], rf"S_{{{N}}}", pos="center", color=COLORS[N], size="footnotesize")
    c.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    c.point((1, 0), label=r"\mathbf{x}_0", pos="below right", r=1.6)
