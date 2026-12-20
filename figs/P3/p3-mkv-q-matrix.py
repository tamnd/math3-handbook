"""P3, Chapter 12, fig:mkv-q-matrix. A chain in continuous time on three states.

Panel (a) draws the Q-matrix ((-3, 2, 1), (1, -2, 1), (1, 2, -3)) as a graph whose arrows carry the rates.
Panel (b) draws one path up to time 5 from state 1, by numpy seed 7: in state x it waits an exponential time of
rate q_x = -q(x, x) and then jumps to y with probability q(x, y)/q_x. The program checks that the path has at
least 8 jumps and visits all three states.
"""

import numpy as np

from mhb.figlib import FULL, figure

Q = np.array([[-3, 2, 1], [1, -2, 1], [1, 2, -3]], dtype=float)
rng = np.random.default_rng(7)
T = 5.0
TIMES, STATES = [0.0], [0]
t, x = 0.0, 0
while True:
    t += rng.exponential(1 / -Q[x, x])
    if t > T:
        break
    p = np.where(np.arange(3) == x, 0, Q[x]) / -Q[x, x]
    x = int(rng.choice(3, p=p))
    TIMES.append(t)
    STATES.append(x)
assert len(TIMES) >= 9 and set(STATES) == {0, 1, 2}

ALT = ("Two panels. (a) Three circles labelled 1, 2 and 3 at the corners of a triangle, joined by pairs of "
       "arrows in both directions, each arrow labelled with its rate. (b) A step path that holds a state for a "
       "random time and then jumps, among the levels 1, 2 and 3, up to time 5.")

POS = [(0.0, 0.0), (2.0, 0.0), (1.0, 1.6)]
R = 0.25


def edge(c, i, j, rate, side):
    p, q = np.array(POS[i]), np.array(POS[j])
    d = (q - p) / np.linalg.norm(q - p)
    n = np.array([-d[1], d[0]]) * 0.09
    c.arrow(tuple(p + d * R + n), tuple(q - d * R + n), color="ink", width=0.6)
    m = (p + q) / 2 + n * side
    c.label(tuple(m), rf"{rate}", pos="center", size="scriptsize")


@figure("p3-mkv-q-matrix", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def qmatrix(a, b):
    a.view(-0.6, 2.6, -0.5, 2.1)
    for k, p in enumerate(POS):
        a.point(p, color="series1", hollow=True, r=8)
        a.label(p, rf"{k + 1}", pos="center", size="footnotesize")
    for i in range(3):
        for j in range(3):
            if i != j:
                edge(a, i, j, int(Q[i, j]), 3.2)
    a.caption = r"the rates $q(x, y)$"
    b.axes(0, T, 0.5, 3.5, xlabel="t", ylabel="X_t", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3], over=0.3,
           origin=(0, 0.5), zero="")
    for k, s in enumerate(TIMES):
        e = TIMES[k + 1] if k + 1 < len(TIMES) else T
        b.segment((s, STATES[k] + 1), (e, STATES[k] + 1), color="series1", width=1.2)
        if k + 1 < len(TIMES):
            b.segment((e, STATES[k] + 1), (e, STATES[k + 1] + 1), color="light", width=0.4, dash="dotted")
    b.caption = r"one path from state $1$"
