"""N6, Chapter 5, fig:lint-opening. A simple function under a graph, one colour for each value.

The function is f(x) = 1 + sin(3x)/2 + x/4 on [0, 3], and phi = floor(2f)/2 takes the values 1/2, 1, 3/2 and 2.
The program finds the runs of each value on a grid of 6000 cells and draws each value in its own series colour.
It checks the measures of the four level sets (about 0.46, 1.11, 0.87 and 0.56), the area 3.76 under phi and the
area 4.44 under f, which the text quotes.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 1 + math.sin(3 * x) / 2 + x / 4


def phi(x):
    return math.floor(2 * f(x)) / 2


M = 6000
XS = [3 * i / M for i in range(M + 1)]
MID = [3 * (i + 0.5) / M for i in range(M)]
RUNS = []
i = 0
while i < M:
    v = phi(MID[i])
    j = i
    while j + 1 < M and phi(MID[j + 1]) == v:
        j += 1
    RUNS.append((XS[i], XS[j + 1], v))
    i = j + 1

MEAS = {v: sum(b - a for a, b, w in RUNS if w == v) for v in (0.5, 1.0, 1.5, 2.0)}
for v, want in zip((0.5, 1.0, 1.5, 2.0), (0.46, 1.11, 0.87, 0.56)):
    assert abs(MEAS[v] - want) < 0.006, MEAS
assert abs(sum(v * m for v, m in MEAS.items()) - 3.76) < 0.01
assert abs(sum(f(x) for x in MID) * 3 / M - 4.44) < 0.01
COLOUR = {0.5: "series1", 1.0: "series2", 1.5: "series3", 2.0: "series4"}

ALT = ("A wavy graph over the interval from 0 to 3, with values from about 0.9 to 2.2. Under it is a shaded "
       "staircase with four heights, 1/2, 1, 3/2 and 2, each in its own colour. The parts at height 1 and at height "
       "3/2 are each spread over three intervals of the x-axis.")


@figure("n6-lint-opening", size=(FULL * 0.9, 2.4), aspect="auto", alt=ALT)
def opening(p):
    p.axes(0, 3.1, 0, 2.3, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1, 1.5, 2],
           yticklabels=["1/2", "1", "3/2", "2"], over=0.2)
    for a, b, v in RUNS:
        p.region([(a, 0), (a, v), (b, v), (b, 0)], color=COLOUR[v], k=0.6, edge=COLOUR[v], width=0.5)
    p.function(f, 0, 3, n=300, color="ink", width=1.2)
    p.label((2.95, f(2.95)), "f", pos="above right", size="footnotesize")
