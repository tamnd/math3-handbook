"""D4, Chapter 11, fig:drnd-potential. The potential over two games of 40 moves with 120 random winning sets.

The board has 40 points, and the 120 winning sets are rng.sample(range(40), 8) for rng = random.Random(2026), so
Phi_0 = 120 / 2^8 = 15/32. Maker moves first. Breaker plays alg:drnd-breaker: it claims a free point of largest
weight, the sum of 2^{-f(A)} over the alive sets A through the point, with a tie to the least point, as BreakerMove in
examples/D4/derandom does. The first Maker claims a point of largest weight in the same way; the second Maker claims a
point by choice() of random.Random(7) from the free points in increasing order. The program checks the peaks 77/128
and 147/256, the first move with potential 0 (22 and 18), that after each round of a move of Breaker and the next move
of Maker the potential is at most its value before, and that Maker claims no winning set in either game.
"""

import random
from fractions import Fraction

from mhb.figlib import FULL, figure, style

POINTS, SIZE = 40, 8
_rng = random.Random(2026)
SETS = [_rng.sample(range(POINTS), SIZE) for _ in range(120)]
FREE, MAKER, BREAKER = 0, 1, 2


def potential(owner):
    return sum((Fraction(1, 2 ** sum(owner[x] == FREE for x in a)) for a in SETS
                if all(owner[x] != BREAKER for x in a)), Fraction(0))


def heaviest(owner):
    w = [Fraction(0)] * POINTS
    for a in SETS:
        if any(owner[x] == BREAKER for x in a):
            continue
        f = sum(owner[x] == FREE for x in a)
        for x in a:
            if owner[x] == FREE:
                w[x] += Fraction(1, 2 ** f)
    return max((x for x in range(POINTS) if owner[x] == FREE), key=lambda x: (w[x], -x))


def play(maker):
    owner = [FREE] * POINTS
    phi = [potential(owner)]
    for t in range(POINTS):
        if t % 2 == 0:
            owner[maker(owner)] = MAKER
        else:
            owner[heaviest(owner)] = BREAKER
        phi.append(potential(owner))
    won = any(all(owner[x] == MAKER for x in a) for a in SETS)
    return phi, won


_r7 = random.Random(7)
GREEDY, WON_G = play(heaviest)
RANDOM, WON_R = play(lambda owner: _r7.choice([x for x in range(POINTS) if owner[x] == FREE]))


def first_zero(phi):
    return next(t for t, p in enumerate(phi) if p == 0)


assert GREEDY[0] == RANDOM[0] == Fraction(15, 32)
assert max(GREEDY) == GREEDY[1] == Fraction(77, 128) and max(RANDOM) == Fraction(147, 256)
assert (first_zero(GREEDY), first_zero(RANDOM)) == (22, 18)
for phi in (GREEDY, RANDOM):
    assert all(phi[t + 2] <= phi[t] for t in range(1, POINTS - 1, 2))
assert not WON_G and not WON_R

ALT = ("A plot of the potential against the move number, from 0 to 40, with two zigzag lines that start at 15/32. "
       "Each line rises after a move of Maker and falls after a move of Breaker. The line of the greedy Maker peaks "
       "at about 0.60 and reaches 0 at move 22; the line of the random Maker peaks at about 0.57 and reaches 0 at "
       "move 18.")


@figure("d4-drnd-potential", size=(FULL, 2.2), aspect="auto", alt=ALT)
def potential_plot(c):
    # y is 25 times the potential, so that the two axes have units of one size
    c.axes(0, 41, 0, 16, xlabel="t", ylabel="", xticks=[0, 10, 20, 30, 40], yticks=[0, 5, 10, 15],
           yticklabels=["0", "0.2", "0.4", "0.6"])
    for phi, col, dash in ((GREEDY, "series1", "solid"), (RANDOM, "series2", "dashed")):
        c.polyline([(t, 25 * float(p)) for t, p in enumerate(phi)], color=col, width=style.CURVE, dash=dash)
    c.text((12, 25 * float(GREEDY[11]) + 1.5), "greedy Maker", pos="right", size="footnotesize", color="series1")
    c.text((8.5, 4), "random Maker", pos="below left", size="footnotesize", color="series2")
