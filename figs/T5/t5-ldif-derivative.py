"""T5, Chapter 8, fig:ldif-derivative. The conjugates of a root of unity in nested discs, with the valuations of
the differences.

v_L(zeta - zeta^a) is the largest power of p that divides a - 1, because zeta^(a-1) has the order p^n divided by it.
"""

import math

from mhb.figlib import FULL, figure


def valuations(p, n):
    return {a: math.gcd(a - 1, p ** n) for a in range(2, p ** n) if a % p}


NINE, EIGHT = valuations(3, 2), valuations(2, 3)
assert NINE == {2: 1, 4: 3, 5: 1, 7: 3, 8: 1} and sum(NINE.values()) == 9
assert EIGHT == {3: 2, 5: 4, 7: 2} and sum(EIGHT.values()) == 8

DISCS = [
    (0.0, r"\mathbb{Q}_3(\zeta_9)", NINE, 3, 1,
     {1: (-0.95, 0.75), 4: (-1.45, -0.35), 7: (-0.35, -0.35), 2: (1.35, 0.95), 5: (1.75, -0.1), 8: (1.2, -1.15)}),
    (6.0, r"\mathbb{Q}_2(\zeta_8)", EIGHT, 4, 2,
     {1: (-0.9, 0.6), 5: (-0.9, -0.55), 3: (1.35, 0.7), 7: (1.35, -0.65)}),
]
CENTER, INNER, OUTER = (-0.9, 0.0), 1.25, 2.35

ALT = ("Two discs. In the left disc a smaller disc has zeta, zeta^4 and zeta^7 with the number 3 at the last two, and "
       "outside it are zeta^2, zeta^5 and zeta^8 with the number 1. In the right disc the smaller disc has zeta and "
       "zeta^5 with the number 4, and outside it are zeta^3 and zeta^7 with the number 2.")


@figure("t5-ldif-derivative", size=(FULL, 2.9), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.5, 8.5, -2.95, 2.45)
    for x0, field, numbers, near, far, places in DISCS:
        c.circle((x0, 0), OUTER, color="ink", width=0.9)
        c.circle((x0 + CENTER[0], CENTER[1]), INNER, color="accent", width=0.9)
        for a, (x, y) in places.items():
            inside = math.hypot(x - CENTER[0], y - CENTER[1]) < INNER
            assert math.hypot(x, y) < OUTER and (a == 1 or numbers[a] == (near if inside else far))
            assert a != 1 or inside
            c.point((x0 + x, y), color="accent" if inside else "ink")
            c.label((x0 + x, y + 0.12), r"\zeta" if a == 1 else rf"\zeta^{a}", pos="above", size="footnotesize", gap=0)
            if a != 1:
                c.label((x0 + x, y - 0.14), str(numbers[a]), pos="below", size="footnotesize", color="muted", gap=0)
        c.label((x0, -2.7), field, pos="center", size="footnotesize", gap=0)
