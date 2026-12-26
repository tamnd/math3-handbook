"""N11, Chapter 10, fig:eks-contact. The upper contact set of a function of one variable.

The function has a value on a grid of 2000 intervals. The smallest concave function above it is the upper hull of the
points of the graph. The contact set is where the two are equal. The program checks that u'' <= 0 there.
"""

import math

from mhb.figlib import FULL, figure

N = 2000


def u(x):
    return 0.8 * math.sin(math.pi * x) + 0.33 * math.sin(5 * math.pi * x) - 0.25 * math.sin(2 * math.pi * x)


def second(x):
    p = math.pi
    return -p * p * (0.8 * math.sin(p * x) + 25 * 0.33 * math.sin(5 * p * x) - 4 * 0.25 * math.sin(2 * p * x))


PTS = [(i / N, u(i / N)) for i in range(N + 1)]
HULL = []
for q in PTS:
    while len(HULL) > 1 and ((HULL[-1][0] - HULL[-2][0]) * (q[1] - HULL[-2][1])
                             - (HULL[-1][1] - HULL[-2][1]) * (q[0] - HULL[-2][0])) >= 0:
        HULL.pop()
    HULL.append(q)
INNER = [q for q in HULL if 0 < q[0] < 1]
RUNS = []
for q in INNER:
    if RUNS and q[0] - RUNS[-1][1] < 1.5 / N:
        RUNS[-1][1] = q[0]
    else:
        RUNS.append([q[0], q[0]])
RUNS = [r for r in RUNS if r[1] > r[0]]
assert len(RUNS) >= 2 and all(second(q[0]) < 1e-9 for q in INNER)

ALT = ("The graph of a function on (0, 1) with several humps, zero at both ends. A dashed concave curve lies above "
       "it. The two agree on a piece at the left end, on a short piece at the top of the middle hump and on a piece "
       "at the right end, drawn thick. Thick segments on the axis mark the same places, and one tangent line at a "
       "contact point lies above the whole graph.")


@figure("n11-eks-contact", size=(FULL * 0.9, 2.2), aspect="auto", alt=ALT)
def draw(c):
    low, high = min(y for _, y in PTS), max(y for _, y in PTS)
    c.axes(0, 1, min(0, low), high * 1.12, xlabel="x", ylabel="", xticks=[1], yticks=(), over=0.05)
    c.path(PTS[::5], color="ink", width=1.1)
    c.path(HULL if len(HULL) < 400 else HULL[::3] + [HULL[-1]], color="muted", width=1.0, dash="dashed")
    for a, b in RUNS:
        run = [q for q in PTS if a <= q[0] <= b]
        c.path(run[::3] + [run[-1]], color="accent", width=2.4)
        c.segment((a, 0), (b, 0), color="accent", width=3.2)
    a, b = RUNS[-1]
    y = a + 0.35 * (b - a)
    s = (u(y + 1e-5) - u(y - 1e-5)) / 2e-5
    assert all(q[1] <= u(y) + s * (q[0] - y) + 1e-6 for q in PTS)
    back = (u(y) - 1.1 * high) / s          # the line starts at the height of the axis
    c.segment((y - back, u(y) - back * s), (min(1, y + 0.2), u(y) + min(1 - y, 0.2) * s), color="ink", width=0.7)
    c.point((y, u(y)), "(y, u(y))", pos="above right", color="ink", r=2, size="footnotesize")
    c.label(((RUNS[0][0] + RUNS[0][1]) / 2, 0), r"\Gamma^+", pos="below", color="accent", size="footnotesize")
