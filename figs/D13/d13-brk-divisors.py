"""D13, Chapter 5, fig:brk-divisors. Left: the 24 divisors of 360 = 2^3 3^2 5, ordered by divisibility, drawn as a
box of 4 x 3 x 2 points. Right: the six prime powers that divide 360 on three ladders. The divisor 60 and its prime
powers 2, 4, 3, 5 are marked. Checked: the points are exactly the divisors of 360, the lines are the covers of
divisibility (d' / d is a prime), the prime powers are the divisors that cover exactly one divisor, and no point lies
closer than 0.25 units to a line that does not end at it."""

import math

from mhb.figlib import FULL, figure

N = 360
DIV = [d for d in range(1, N + 1) if N % d == 0]
assert len(DIV) == 24


def exps(d):
    e = []
    for p in (2, 3, 5):
        k = 0
        while d % p == 0:
            d //= p
            k += 1
        e.append(k)
    return tuple(e)


COVERS = [(d, e) for d in DIV for e in DIV if e % d == 0 and e // d in (2, 3, 5)]
# a divisor is join-irreducible when it covers exactly one divisor; these are the prime powers
IRR = [d for d in DIV if sum(1 for u, v in COVERS if v == d) == 1]
assert sorted(IRR) == [2, 3, 4, 5, 8, 9]
MARK = {60, 2, 4, 3, 5}
assert all(60 % d == 0 for d in MARK)

UA, UB, UC = (0.8, 0.3), (-0.6, 0.3), (-0.2, 1.4)
POS = {}
for d in DIV:
    a, b, c = exps(d)
    POS[d] = (a * UA[0] + b * UB[0] + c * UC[0], a * UA[1] + b * UB[1] + c * UC[1])


def segdist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


assert min(segdist(POS[d], POS[u], POS[v]) for d in DIV for u, v in COVERS if d not in (u, v)) > 0.25

# the ladders: one column for each prime, its powers going up
LX = {2: 3.4, 3: 4.1, 5: 4.8}
LAD = {}
for q in IRR:
    p = next(p for p in (2, 3, 5) if q % p == 0)
    LAD[q] = (LX[p], 0.2 + 0.85 * (round(math.log(q, p)) - 1))

ALT = ("Left: 24 dots for the divisors of 360, drawn as a box with 4 points along one edge, 3 along the second and 2 "
       "along the third. Each dot carries its number, from 1 at the bottom to 360 at the top. Right: three short "
       "vertical ladders, 2, 4, 8 and 3, 9 and 5. The dots 60, 2, 4, 3 and 5 are coloured in the box, and 2, 4, 3 "
       "and 5 are coloured on the ladders.")


@figure("d13-brk-divisors", size=(FULL, 2.9), aspect="equal", alt=ALT)
def draw(c):
    for u, v in COVERS:
        c.segment(POS[u], POS[v], width=0.5, color="muted")
    for d in DIV:
        col = "accent" if d in MARK else "ink"
        c.point(POS[d], label=str(d), pos="auto", r=2.0 if d in MARK else 1.5, color=col, lcolor="ink",
                size="scriptsize", halo=True)
    for p in (2, 3, 5):
        steps = sorted((q for q in IRR if q % p == 0))
        for u, v in zip(steps, steps[1:]):
            c.segment(LAD[u], LAD[v], width=0.6)
    for q in IRR:
        col = "accent" if q in MARK else "ink"
        c.point(LAD[q], label=str(q), pos="right", r=2.0, color=col, lcolor="ink", size="scriptsize")
