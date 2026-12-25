"""D5, Chapter 5, fig:ffc-trace. The trace a + a^2 + a^4 + a^8 of each element of F_16, on the circle of fig:ffc-opening.

The program computes the trace of alpha^k for all k and of 0, and checks that it is 1 for 8 elements, which are the
conjugates of alpha^3 and of alpha^7.
"""

from math import cos, pi, sin

from mhb.figlib import figure

EXP = [1]
for _ in range(14):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b10011 if a & 16 else a)
LOG = {a: k for k, a in enumerate(EXP)}
assert len(LOG) == 15 and EXP[4] == 0b0011  # alpha generates, and alpha^4 = alpha + 1


def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[(LOG[a] + LOG[b]) % 15]


def trace(a):
    t = 0
    for _ in range(4):
        t, a = t ^ a, mul(a, a)
    return t


TR = [trace(a) for a in EXP]
assert set(TR) == {0, 1} and trace(0) == 0
ONES = {k for k in range(15) if TR[k] == 1}
assert ONES == {3 * 2**i % 15 for i in range(4)} | {7 * 2**i % 15 for i in range(4)} and len(ONES) == 8


def at(k, r=1.0):
    t = pi / 2 - 2 * pi * k / 15
    return r * cos(t), r * sin(t)


def name(k):
    return "1" if k == 0 else r"\alpha" if k == 1 else rf"\alpha^{{{k}}}"


ALT = ("A circle with the 15 powers of alpha, clockwise from 1 at the top, and the element 0 in the center. The points at "
       "the exponents 3, 6, 7, 9, 11, 12, 13 and 14 are filled and have trace 1. The points at the exponents 0, 1, 2, 4, "
       "5, 8 and 10 and the point in the center are hollow and have trace 0.")


@figure("d5-ffc-trace", size=(3.6, 3.1), alt=ALT)
def trace_circle(c):
    c.circle((0, 0), 1, color="muted", width=0.6)
    for k in range(15):
        c.point(at(k), color="accent" if k in ONES else "ink", hollow=k not in ONES, r=3.0)
        c.label(at(k, 1.17), name(k), pos="center", size="footnotesize", gap=0, color="accent" if k in ONES else "ink")
    c.point((0, 0), color="ink", hollow=True, r=3.0)
    c.label((0, 0), "0", pos="right", size="footnotesize", gap=5)
