"""S24, Chapter 6, fig:pmc-plot (01-pmc-motion.md).

The curve x = t^2, y = t^3 - 3t for -2.1 <= t <= 2.1, drawn from a table of values. The points for t = -2, ..., 2
are marked. The curve passes through (3, 0) twice, at t = -sqrt 3 and t = sqrt 3.
"""
import math

from mhb.figlib import HALF, figure


def P(t):
    return (t * t, t ** 3 - 3 * t)


TAB = {-2: (4, -2), -1: (1, 2), 0: (0, 0), 1: (1, -2), 2: (4, 2)}
for t, p in TAB.items():
    assert P(t) == p
r3 = math.sqrt(3)
assert abs(P(r3)[1]) < 1e-12 and abs(P(-r3)[1]) < 1e-12 and abs(P(r3)[0] - 3) < 1e-12

ALT = ("Axes with x from 0 to 4.5 and y from -3 to 3. A curve shaped like a loop with two tails. It starts at the "
       "lower right near (4.4, -3), passes (4, -2) at t = -2, rises through (3, 0), reaches (1, 2) at t = -1, turns "
       "through the origin at t = 0 to (1, -2) at t = 1, rises through (3, 0) again and on to (4, 2) at t = 2. "
       "Arrows on the curve show the direction of increasing t.")


@figure("s24-pmc-plot", size=(HALF, 2.6), aspect="equal", alt=ALT)
def plot(c):
    c.axes(0, 4.7, -3.2, 3.2, xticks=[1, 2, 3, 4], yticks=[-2, 2], xticklabels=["1", "2", "", "4"])
    c.label((3, 0), "3", pos="below", size="footnotesize", gap=12)   # between the two branches
    n = 200
    c.curve([P(-2.1 + 4.2 * i / n) for i in range(n + 1)])
    pos = {-2: "right", -1: "above", 0: "left", 1: "below", 2: "right"}
    for t, p in TAB.items():
        c.point(p, f"t = {t}", pos=pos[t], color="ink", size="footnotesize")
    for t in (-1.5, -0.5, 0.5, 1.5):
        a, b = P(t), P(t + 0.08)
        c.arrow(a, b, color="accent", width=1.2)
    c.point((3, 0), color="accent", hollow=True, r=2.6)
