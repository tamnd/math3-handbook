"""D11, Chapter 3, fig:mono-opening. The pentagon process of IMO 1986, Problem 3, from one start, step by step.

Five integers with a positive sum stand at the vertices of a pentagon. While some number y is negative, a step adds
y to its two neighbours and replaces y by -y. The method: the program starts from 2, -3, 4, -1, 1 (sum 3), always
acts at the first negative number, and checks that the process stops after 4 steps. It also computes the monovariant
f, the sum of the squares of the differences of the two neighbours of each vertex, and checks that each step lowers
f by exactly 2|y| times the sum: 42, 24, 18, 12, 6.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _d11 import on_circle  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

START = [2, -3, 4, -1, 1]


def f(x):
    return sum((x[(i + 1) % 5] - x[(i - 1) % 5]) ** 2 for i in range(5))


def run(x):
    out, acted = [tuple(x)], []
    while any(v < 0 for v in x):
        i = next(j for j in range(5) if x[j] < 0)
        y = x[i]
        x = list(x)
        x[(i - 1) % 5] += y
        x[i] = -y
        x[(i + 1) % 5] += y
        out.append(tuple(x))
        acted.append(i)
    return out, acted


STATES, ACTED = run(START)
S = sum(START)
assert S == 3 and all(sum(s) == S for s in STATES)
assert STATES[-1] == (0, 2, 0, 0, 1) and len(STATES) == 5
assert [f(s) for s in STATES] == [42, 24, 18, 12, 6]
assert all(f(STATES[t]) - f(STATES[t + 1]) == 2 * abs(STATES[t][ACTED[t]]) * S for t in range(len(ACTED)))

ALT = ("Five small pentagons in a row, joined by arrows. They carry the numbers 2, -3, 4, -1, 1, then -1, 3, 1, -1, "
       "1, then 1, 2, 1, -1, 0, then 1, 2, 0, 1, -1, and last 0, 2, 0, 0, 1, with no negative number. In each of the "
       "first four the negative number that the next step acts on is shaded. Under the pentagons the value of f is "
       "written: 42, 24, 18, 12 and 6.")

P = on_circle([90 - 72 * i for i in range(5)], r=0.42)
GAP = 1.25


@figure("d11-mono-opening", size=(FULL, 1.35), alt=ALT)
def opening(c):
    for t, s in enumerate(STATES):
        x0 = t * GAP
        pts = [(x0 + p[0], p[1]) for p in P]
        c.polygon(pts, color="muted", width=0.5)
        for i, p in enumerate(pts):
            acted = t < len(ACTED) and ACTED[t] == i
            c.circle(p, 0.13, color="ink", width=0.5, fill=tint("accent", 0.5) if acted else "white")
            c.label(p, str(s[i]), pos="center", size="scriptsize")
        c.label((x0, -0.72), rf"f = {f(s)}", pos="center", size="footnotesize")
        if t + 1 < len(STATES):
            c.arrow((x0 + 0.5, 0.0), (x0 + GAP - 0.5, 0.0), color="muted", width=0.5)
