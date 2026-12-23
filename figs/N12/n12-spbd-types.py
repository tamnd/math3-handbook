"""N12, Chapter 3, fig:spbd-types. Distribution functions of the three types of measure on [0, 1].

(a) Pure point: (delta_0.2 + 2 delta_0.5 + delta_0.8)/4, a staircase. (b) Absolutely continuous: the density
6 lambda (1 - lambda), with distribution function 3 lambda^2 - 2 lambda^3. (c) Singular continuous: the Cantor function,
computed from the ternary digits to depth 30. The program checks F(1/4) = 1/3, F(1/3) = F(2/3) = 1/2, F(3/4) = 2/3
for the Cantor function, its flatness on the removed middle third, and the masses of (a) and (b).
"""

import numpy as np

from mhb.figlib import FULL, figure

ATOMS = [(0.2, 0.25), (0.5, 0.5), (0.8, 0.25)]


def stair(x):
    return sum(w for t, w in ATOMS if t <= x)


def smooth(x):
    return 3 * x * x - 2 * x ** 3


def cantor(x, depth=30):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    v, s = 0.0, 0.5
    for _ in range(depth):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return v + s
        v += s * (d // 2)
        s /= 2
    return v


assert stair(1) == 1 and smooth(1) == 1 and smooth(0.5) == 0.5
assert abs(cantor(0.25) - 1 / 3) < 1e-8 and abs(cantor(0.75) - 2 / 3) < 1e-8
assert cantor(1 / 3 + 1e-12) == 0.5 and cantor(0.5) == 0.5 and cantor(2 / 3 - 1e-12) == 0.5
XS = np.linspace(0, 1, 2188)
CF = [cantor(float(x)) for x in XS]
assert all(b >= a for a, b in zip(CF, CF[1:]))
assert max(abs(b - a) for a, b in zip(CF, CF[1:])) < 0.01

ALT = ("Three panels, each a rising function from 0 to 1 on [0, 1]. Left: a staircase with jumps 1/4, 1/2, 1/4 at 0.2, "
       "0.5 and 0.8. Middle: a smooth S-shaped curve. Right: the Cantor function, a devil's staircase that rises "
       "continuously but is flat on the middle third and on infinitely many smaller intervals.")


@figure("n12-spbd-types", size=(FULL, 1.75), panels=3, aspect="auto", alt=ALT)
def types(a, b, c):
    for p in (a, b, c):
        p.axes(0, 1, 0, 1.08, xlabel=r"\lambda", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1])
    pts = [0, 0.2, 0.5, 0.8, 1]
    for i in range(len(pts) - 1):
        a.path([(pts[i], stair(pts[i])), (pts[i + 1], stair(pts[i]))], color="accent", width=1.2)
    for t, w in ATOMS:
        a.point((t, stair(t) - w), color="accent", hollow=True, r=1.5)
        a.point((t, stair(t)), color="accent", r=1.5)
    b.function(smooth, 0, 1, n=200, color="accent")
    c.curve(list(zip(XS, CF)), color="accent")
    a.caption = "pure point"
    b.caption = "absolutely continuous"
    c.caption = "singular continuous"
