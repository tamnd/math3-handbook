"""P3, Chapter 12, fig:mkv-matrix-exponential. The first row of e^{tQ} for the three-state chain.

For Q = ((-3, 2, 1), (1, -2, 1), (1, 2, -3)) the matrix Q + 4I has each row equal to 4 (1/4, 1/2, 1/4), so
e^{tQ} = Pi + e^{-4t} (I - Pi), where each row of Pi is the stationary law. The curves draw P_1(X_t = y) for
y = 1, 2, 3 and t in [0, 1.5]. The dots are the fractions of 4000 runs from state 1 in each state at
t = 0.1, 0.2, ..., 1.5, by numpy seed 8. The program checks that each dot is within 0.04 of its curve.
"""

import numpy as np

from mhb.figlib import FULL, figure

Q = np.array([[-3, 2, 1], [1, -2, 1], [1, 2, -3]], dtype=float)
PI = np.array([0.25, 0.5, 0.25])
rng = np.random.default_rng(8)
TS = np.round(np.arange(0.1, 1.51, 0.1), 2)


def exact(t):
    return PI + np.exp(-4 * t) * (np.eye(3)[0] - PI)


def state_at(t):
    s, x = 0.0, 0
    while True:
        s += rng.exponential(1 / -Q[x, x])
        if s > t:
            return x
        p = np.where(np.arange(3) == x, 0, Q[x]) / -Q[x, x]
        x = int(rng.choice(3, p=p))


DOTS = np.array([np.bincount([state_at(t) for _ in range(4000)], minlength=3) / 4000 for t in TS])
assert all(np.abs(DOTS[k] - exact(t)).max() < 0.04 for k, t in enumerate(TS))

ALT = ("Three curves against t from 0 to 1.5. One starts at 1 and falls to 1/4, one starts at 0 and rises to 1/2, "
       "one starts at 0 and rises to 1/4. Dots from a simulation lie close to each curve.")

X = np.linspace(0, 1.5, 151)
SER = ["series1", "series2", "series3"]


@figure("p3-mkv-matrix-exponential", size=(FULL * 0.62, 2.0), aspect="auto", alt=ALT)
def matexp(a):
    a.axes(0, 1.5, 0, 1, xlabel="t", ylabel="", xticks=[0.5, 1, 1.5], yticks=[0.25, 0.5, 0.75, 1], over=0.08)
    for y in range(3):
        a.curve([(float(t), float(exact(t)[y])) for t in X], color=SER[y], width=1.0)
        for k, t in enumerate(TS):
            a.point((float(t), float(DOTS[k, y])), color=SER[y], r=1.2)
    a.label((0.22, 0.6), r"P_1(X_t = 1)", pos="right", size="scriptsize", color=SER[0])
    a.label((1.5, 0.5), r"P_1(X_t = 2)", pos="above left", size="scriptsize", color=SER[1])
    a.label((0.55, 0.2), r"P_1(X_t = 3)", pos="below right", size="scriptsize", color=SER[2])
