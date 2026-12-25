"""P4, Chapter 6, fig:ctq-backward. The backward equation as a decomposition by the first jump.

A drawing without data: a time axis with the short first interval from 0 to h and the remaining time t.
"""

import numpy as np

from mhb.figlib import FULL, figure

H, T = 1.5, 6.4
MID = [(0.95, r"z_1", r"q(x, z_1) h"), (0.0, "x", r"1 - q(x) h"), (-0.95, r"z_2", r"q(x, z_2) h")]
assert 0 < H < T

if __name__ == "__main__":
    print(f"{len(MID)} branches")

ALT = ("Three lines leave the state x at the time 0. In the short interval up to h one goes up to z_1, one stays in x and "
       "one goes down to z_2, with the probabilities q(x, z_1) h, 1 - q(x) h and q(x, z_2) h. From each of the three "
       "states a wavy arrow leads to the state y at the time t + h, marked with P_t from this state to y.")


def wave(p, q, amp, n=60):
    p, q = np.array(p, float), np.array(q, float)
    s = np.linspace(0, 1, n)
    y = p[1] + (q[1] - p[1]) * s + amp * np.sin(6 * np.pi * s) * np.sin(np.pi * s)
    return [(float(p[0] + (q[0] - p[0]) * u), float(v)) for u, v in zip(s, y)]


@figure("p4-ctq-backward", size=(FULL, 2.3), aspect="auto", alt=ALT)
def backward(c):
    c.view(-0.5, T + 0.6, -1.95, 1.4)
    c.region([(0, -1.4), (H, -1.4), (H, 1.35), (0, 1.35)], color="light", k=0.6)
    c.path([(-0.2, -1.4), (T + 0.45, -1.4)], color="ink", width=0.5, arrow="->")
    for x, s in ((0, "0"), (H, "h"), (T, "t + h")):
        c.tick((x, -1.4), (0, 1))
        c.label((x, -1.4), s, pos="below", size="footnotesize")
    for y, name, w in MID:
        c.path([(0, 0), (H, y)], color="series1", width=0.9)
        c.path(wave((H + 0.05, y), (T - 0.08, 0.06 * y), 0.09), color="series2", width=0.7, arrow="->")
        c.point((H, y))
        c.label((H, y), name, pos="above right" if y >= 0 else "below right", size="footnotesize")
        c.label((H + 2.4, 0.56 * y + (0.13 if y >= 0 else -0.13)), rf"P_t({name}, y)",
                pos="above" if y >= 0 else "below", size="footnotesize", color="series2")
    c.label((0.62, 0.55), MID[0][2], pos="above", size="scriptsize", color="series1")
    c.label((0.85, 0.0), MID[1][2], pos="above", size="scriptsize", color="series1")
    c.label((0.62, -0.55), MID[2][2], pos="below", size="scriptsize", color="series1")
    c.point((0, 0), "x", pos="left")
    c.point((T, 0), "y", pos="right")
