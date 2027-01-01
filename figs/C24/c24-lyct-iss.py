"""C24, Chapter 5, fig:lyct-iss. A state of x' = -x^3 + u, its bound, and the input (Section 5.4).

The input is u = 0.5 on [3, 6] and u = 0 otherwise, and x(0) = 2. The bound of the worked example is
beta(r, t) + gamma(||u||_t) with beta(r, t) = sqrt(2) r / sqrt(1 + r^2 t) and gamma(s) = 2^(5/6) s^(1/3), so
gamma(0.5) = sqrt(2). The program integrates the equation by Runge-Kutta steps, checks the step against the exact
solution 2 / sqrt(1 + 8t) on [0, 3], checks that the state stays below the bound, and checks that the label boxes
keep away from the three curves.
"""

import math

import numpy as np

from mhb.figlib import figure

X0, T1, T2, UON, TEND = 2.0, 3.0, 6.0, 0.5, 10.0


def u(t):
    return UON if T1 <= t <= T2 else 0.0


def beta(r, t):
    return math.sqrt(2) * r / math.sqrt(1 + r * r * t)


def gamma(s):
    return 2 ** (5 / 6) * s ** (1 / 3)


def unorm(t):
    return UON if t >= T1 else 0.0


def bound(t):
    return beta(X0, t) + gamma(unorm(t))


assert abs(gamma(UON) - math.sqrt(2)) < 1e-12

# Runge-Kutta with the switch times on the grid
N = 10000
H = TEND / N
TS = [0.0]
XS = [X0]
x = X0
for k in range(N):
    t = k * H
    tm = t + H / 2
    k1 = -x ** 3 + u(t + 1e-12)
    k2 = -(x + H / 2 * k1) ** 3 + u(tm)
    k3 = -(x + H / 2 * k2) ** 3 + u(tm)
    k4 = -(x + H * k3) ** 3 + u(t + H - 1e-12)
    x = x + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    TS.append((k + 1) * H)
    XS.append(x)

for t, xv in zip(TS, XS):
    if t <= T1:
        assert abs(xv - X0 / math.sqrt(1 + 2 * X0 * X0 * t)) < 1e-8
    assert xv < bound(t) - 0.05
# the state approaches the equilibrium 0.5^(1/3) while the input is on
assert abs(XS[int(T2 / H)] - UON ** (1 / 3)) < 0.06

STATE = list(zip(TS[::25], XS[::25]))
BOUND1 = [(t, bound(t)) for t in np.linspace(0, T1 - 1e-9, 120)]
BOUND2 = [(t, bound(t)) for t in np.linspace(T1, TEND, 120)]
INPUT = [(T1, 0.0), (T1, UON), (T2, UON), (T2, 0.0)]

# label anchor and box (t range, y range)
LAB = {"x(t)": ((4.5, 1.05), (4.1, 4.9, 0.95, 1.15)),
       "u(t)": ((4.5, 0.31), (4.15, 4.85, 0.23, 0.39))}
TXT = ((8.4, 2.2), (7.6, 9.2, 2.1, 2.3))


def far(box, pts, n=6):
    x0, x1, y0, y1 = box
    dense = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        for s in np.linspace(0, 1, n):
            dense.append((a + s * (c - a), b + s * (d - b)))
    return not any(x0 <= p <= x1 and y0 <= q <= y1 for p, q in dense)


for _, box in list(LAB.values()) + [TXT]:
    for pts in (STATE, BOUND1, BOUND2, INPUT):
        assert far(box, pts), box

ALT = ("Axes with the time t from 0 to 10 across and values from 0 to 3 up. The state starts at 2 and falls fast. "
       "Between t = 3 and t = 6 a dotted input of height 0.5 is on, and the state rises to about 0.8; after t = 6 it "
       "falls toward 0. A dashed bound starts near 2.8, falls, jumps up by 1.41 at t = 3 and then stays above 1.4.")


@figure("c24-lyct-iss", size=(4.25, 2.2), aspect="auto", alt=ALT)
def iss(a):
    a.view(-0.8, 10.9, -0.35, 3.15)
    a.axes(0, 10.2, 0, 2.9, xlabel="t", ylabel="", xticks=[3, 6, 9], yticks=[1, 2], over=0.25)
    a.curve(BOUND1, color="muted", width=0.8, dash="dashed")
    a.curve(BOUND2, color="muted", width=0.8, dash="dashed")
    a.polyline(INPUT, color="ink", width=0.6, dash="dotted")
    a.curve(STATE, color="accent")
    for name, (p, _) in LAB.items():
        a.label(p, name, pos="center")
    a.text(TXT[0], "bound", pos="center")
