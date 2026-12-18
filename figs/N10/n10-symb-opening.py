"""N10, Chapter 8, fig:symb-opening. The points of [0, 1] whose orbits under f(x) = 4.5 x (1 - x) stay in [0, 1]
for one, two and three steps, with the itineraries of the eight intervals of the third stage.

The intervals come from alg:symb-itinerary, by the inverse branches of f. The program checks that each stage is a
union of 2^n disjoint intervals, nested in the previous stage, that the midpoint of each interval has the itinerary
that labels it, that |f'| >= 1.5 on the first stage (here mu > 2 + sqrt 5), and that the intervals of stage n are
at most (1/3) 1.5^-(n-1) long.
"""

import math

from n10kit import draw_graph
from n10symb import all_words, itinerary, logistic, logistic_interval, wstr

from mhb.figlib import WIDE, figure, style

MU = 4.5
F = logistic(MU)
STAGES = {n: sorted((logistic_interval(MU, w), w) for w in all_words(n)) for n in (1, 2, 3)}
for n, ivs in STAGES.items():
    assert len(ivs) == 2 ** n
    for ((a, b), _), ((c, d), _) in zip(ivs, ivs[1:]):
        assert b < c
    for (a, b), w in ivs:
        assert itinerary(MU, (a + b) / 2, n) == w
        assert b - a <= (1 / 3) * 1.5 ** -(n - 1) + 1e-12
        if n > 1:
            pa, pb = logistic_interval(MU, w[:-1])
            assert pa <= a and b <= pb
A = STAGES[1][0][0][1]
assert abs(A - 1 / 3) < 1e-12 and abs(MU * (1 - 2 * A) - 1.5) < 1e-12
assert MU > 2 + math.sqrt(5)

ALT = ("The graph of a parabola over [0, 1] that rises above the top of the unit square in its middle third. "
       "Below the axis, three rows of short bars: two bars, the outer thirds; then four; then eight shorter bars, "
       "labelled by words of three binary digits in the order 000, 001, 011, 010, 110, 111, 101, 100.")

ROWS = {1: -0.13, 2: -0.24, 3: -0.35}


@figure("n10-symb-opening", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.12, 1.06, -0.62, 1.2)
    c.axes(0, 1, 0, 1.15, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1], yticks=[1],
           xticklabels=["", "", "1"], origin=(0, 0), zero="0", over=0.03)
    c.path([(0, 1), (1, 1)], color="muted", width=style.CTRL, dash="dashed")
    draw_graph(c, F, 0, A, color="ink", ylo=0, yhi=1)
    draw_graph(c, F, 1 - A, 1, color="ink", ylo=0, yhi=1)
    draw_graph(c, F, A, 1 - A, color="muted", ylo=0.999, yhi=1.2)
    for n, y in ROWS.items():
        c.text((-0.03, y), f"$n = {n}$", pos="left", size="scriptsize")
        for (a, b), w in STAGES[n]:
            c.path([(a, y), (b, y)], color="accent", width=2.2)
    for k, ((a, b), w) in enumerate(STAGES[3]):
        c.text(((a + b) / 2, ROWS[3] - (0.08 if k % 2 == 0 else 0.17)), wstr(w), size="scriptsize")
    for (a, b), w in STAGES[1]:
        c.label(((a + b) / 2, ROWS[1] + 0.06), f"I_{w[0]}", size="scriptsize")
