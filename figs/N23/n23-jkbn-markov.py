"""N23, Chapter 13, fig:jkbn-markov. |T_6'| on [-1, 1] with the bounds 6/sqrt(1 - x^2) and 36.

The program checks that T_6' stays below both bounds and meets the first one at the 6 zeros cos((2k-1) pi/12) of T_6.
"""

import math

from mhb.figlib import figure


def dT6(x):
    return 192 * x ** 5 - 192 * x ** 3 + 36 * x


def bound(x):
    return 6 / math.sqrt(1 - x * x)


for _k in range(1, 7):
    _x = math.cos((2 * _k - 1) * math.pi / 12)
    assert abs(abs(dT6(_x)) - bound(_x)) < 1e-9
assert dT6(1) == 36
assert all(abs(dT6(-1 + k / 1000)) <= min(36, bound(-1 + k / 1000)) + 1e-9 for k in range(1, 2000))
END = math.sqrt(1 - (6 / 39) ** 2)

ALT = ("Curves over x from minus 1 to 1. The solid curve is 36 at both ends, falls steeply to 0 and then forms four low arches with "
       "heights of about 9 and 6. A dashed curve lies on top of the arches like a bowl, from 6 in the middle up to the edge of the "
       "picture close to the ends, and touches the solid curve at six places. A dotted level line lies at 36.")


@figure("n23-jkbn-markov", size=(4.77, 2.7), aspect="auto", alt=ALT)
def markov(c):
    c.axes(-1.08, 1.04, 0, 41, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 6, 12, 24, 36], over=0.12, zero="",
           origin=(-1.08, 0))
    c.segment((-1, 36), (1, 36), color="series3", width=1.1, dash="dotted")
    c.function(bound, -END, END, n=600, color="series2", width=1.0, dash="dashed")
    zeros = [s * math.sqrt((192 + q * math.sqrt(192 ** 2 - 4 * 192 * 36)) / 384) for s in (-1, 1) for q in (-1, 1)] + [0.0]
    xs = sorted([-1 + k / 300 for k in range(601)] + zeros)
    cuts = [-1.0, *sorted(zeros), 1.0]
    for a, b in zip(cuts, cuts[1:]):
        c.polyline([(x, abs(dT6(x))) for x in xs if a <= x <= b], color="series1", width=1.3)
