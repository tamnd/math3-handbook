"""T8, Chapter 2, fig:dcfr-spectrum. The part of the Lagrange spectrum below 3, and values up to Hall's ray.

The values below 3 are sqrt(9 - 4/m^2) for the Markov numbers m. The program finds the Markov numbers from the tree, and
computes two values between 3 and 6 from periods with the formula sqrt(D)/min s of the chapter. The ray from 6 on
rests on Hall's theorem.
"""

from math import sqrt

from mhb.figlib import FULL, figure


def value(c):
    lows = []
    for i in range(len(c)):
        p, p1, q, q1 = 1, 0, 0, 1
        for a in c[i:] + c[:i]:
            p, p1, q, q1 = a * p + p1, p, a * q + q1, q
        lows.append(q)
        t = p + q1
    return sqrt(t * t - 4 * (-1) ** len(c)) / min(lows)


NUMBERS, stack = {1, 2}, [(1, 2, 5)]
while stack:
    x, y, z = stack.pop()
    if z <= 1000:
        NUMBERS.add(z)
        stack += [(x, z, 3 * x * z - y), (y, z, 3 * y * z - x)]
NUMBERS = sorted(NUMBERS)
assert NUMBERS[:7] == [1, 2, 5, 13, 29, 34, 89]
LOW = {m: sqrt(9 - 4 / m ** 2) for m in NUMBERS}
for m, c in ((1, [1]), (2, [2]), (5, [2, 2, 1, 1]), (13, [2, 2, 1, 1, 1, 1]), (29, [2, 2, 2, 2, 1, 1])):
    assert abs(LOW[m] - value(c)) < 1e-12
MID = [value(c) for c in ([2, 1], [3])]
assert abs(MID[0] - sqrt(12)) < 1e-12 and abs(MID[1] - sqrt(13)) < 1e-12

ALT = ("Two number lines. The upper one goes from 2.2 to 3.05 and has dots at 2.236, 2.828, 2.973 and 2.996, and more dots "
       "close to 3. Between 2.236 and 2.828 there is no dot. The lower one goes from 2 to 7. It has the dots below 3, one at 3, "
       "one at 3.46, one at 3.61, and a thick ray from 6 on.")


@figure("t8-dcfr-spectrum", size=(FULL, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.3, 10.4, -2.4, 1.0)

    def up(x):
        return (x - 2.2) / 0.85 * 10

    def low(x):
        return (x - 2) / 5 * 10

    c.segment((0, 0), (10, 0), color="muted", width=0.6)
    for m, v in LOW.items():
        c.point((up(v), 0), color="series1", r=1.7)
    for m, name in ((1, r"\sqrt5"), (2, r"\sqrt8"), (5, r"\tfrac{\sqrt{221}}{5}")):
        c.label((up(LOW[m]), 0), name, pos="above", size="scriptsize", gap=4)
        c.label((up(LOW[m]), 0), f"m={m}", pos="below", size="scriptsize", gap=4)
    c.segment((up(3), -0.18), (up(3), 0.18), color="ink", width=0.6)
    c.label((up(3), 0.1), "3", pos="above", size="scriptsize", gap=4)
    y = -1.6
    c.segment((0, y), (10, y), color="muted", width=0.6)
    for x in range(2, 8):
        c.segment((low(x), y - 0.12), (low(x), y + 0.12), color="muted", width=0.5)
        c.label((low(x), y), str(x), pos="below", size="scriptsize", gap=5)
    for v in list(LOW.values()) + [3] + MID:
        c.point((low(v), y), color="series1", r=1.7)
    c.label((low(MID[0]), y), r"\sqrt{12}", pos="above left", size="scriptsize", gap=3)
    c.label((low(MID[1]), y), r"\sqrt{13}", pos="above right", size="scriptsize", gap=3)
    c.segment((low(6), y), (low(7) + 0.2, y), color="series1", width=2.6)
    c.text((low(6.5), y), "Hall's ray", pos="above", size="scriptsize", gap=5)
