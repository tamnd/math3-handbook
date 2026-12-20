"""A6, Chapter 12, fig:jrad-lifting. Lifting the idempotent 3 of Z/6 to Z/72 with the step a -> 3a^2 - 2a^3.

The 72 elements sit on a circle, n at the angle 90 - 5n degrees. The class 3 + (6) is the twelve elements 3, 9, ..., 69.
The program checks the steps 3 -> 45 -> 9, that each stays in the class, that the errors a^2 - a are 6, 36 and 0, and
that 9 is the only idempotent of the class, by the uniqueness in a commutative ring.
"""

import math

from mhb.figlib import FULL, figure

M = 72
CLASS = [n for n in range(M) if n % 6 == 3]
assert len(CLASS) == 12 and CLASS[0] == 3 and CLASS[-1] == 69


def step(a):
    return (3 * a * a - 2 * a ** 3) % M


STEPS = [3]
while (STEPS[-1] ** 2 - STEPS[-1]) % M:
    STEPS.append(step(STEPS[-1]))
assert STEPS == [3, 45, 9]
assert all(a % 6 == 3 for a in STEPS)
assert [(a * a - a) % M for a in STEPS] == [6, 36, 0]
assert [n for n in CLASS if (n * n - n) % M == 0] == [9]

ALT = ("72 small dots on a circle for the elements of Z mod 72, with 0 at the top and the numbers increasing clockwise. "
       "The twelve dots of the class 3 + (6) are larger and in the accent colour. Arrows go from 3 to 45 and from 45 "
       "to 9. Beside the circle, the errors a squared minus a: 6 for 3, 36 for 45, and 0 for 9.")

RAD = 1.1


def pos(n):
    t = math.radians(90 - 5 * n)
    return (RAD * math.cos(t), RAD * math.sin(t))


@figure("a6-jrad-lifting", size=(FULL, 2.6), alt=ALT)
def lifting(c):
    c.circle((0, 0), RAD, color="light", width=0.5)
    for n in range(M):
        if n in CLASS:
            c.point(pos(n), color="accent", r=2.0)
        else:
            c.point(pos(n), color="muted", r=0.9)
    for n, where in ((0, "above"), (3, "above right"), (9, "right"), (45, "below left")):
        c.label(pos(n), str(n), pos=where, size="scriptsize")
    for a, b in zip(STEPS, STEPS[1:]):
        p, q = pos(a), pos(b)
        c.arrow((0.92 * p[0], 0.92 * p[1]), (0.92 * q[0], 0.92 * q[1]), color="accent", width=0.7)
    for k, a in enumerate(STEPS):
        c.label((RAD + 0.8, 0.5 - 0.42 * k), rf"a = {a},\quad a^2 - a = {(a * a - a) % M}", pos="right",
                size="footnotesize")
