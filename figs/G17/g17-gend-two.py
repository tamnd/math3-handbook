"""G17, Chapter 5, fig:gend-two.

The ladder, the Cayley graph of Z x Z/2. K consists of the columns 0 and 1, A of the columns from 2 on, and g is the
translation by 3. So gK lies in A, and F = A minus gA consists of the columns 2, 3, 4. The program checks that the
translates of F tile the ladder.
"""

from mhb.figlib import FULL, figure, tint

LO, HI, STEP = -5, 11, 3
K = {0, 1}
A = set(range(2, HI + 1))
GA = {x + STEP for x in A} & set(range(LO, HI + 1))
F = A - GA
assert {x + STEP for x in K} <= A and GA < A and F == {2, 3, 4}
TILES = {n: {x + STEP * n for x in F} for n in range(-3, 4)}
assert all(sum(x in t for t in TILES.values()) == 1 for x in range(LO, HI + 1))
ALT = ("A ladder that goes on to the left and to the right. Two columns form the set K, and the same two columns "
       "three steps to the right form gK. The ladder is divided into blocks of three columns with the names g to the "
       "minus 2 F, g to the minus 1 F, F, gF and g squared F. The block F is coloured. Long arrows show A, from the "
       "start of F to the right, and gA, from the end of F to the right.")


@figure("g17-gend-two", size=(FULL, 1.75), alt=ALT)
def two(a):
    a.view(LO - 0.9, HI + 0.9, -2.55, 2.75)
    for n, tile in TILES.items():
        x0, x1 = max(min(tile) - 0.44, LO - 0.8), min(max(tile) + 0.44, HI + 0.8)
        if x0 < x1:
            a.path([(x0, -0.55), (x1, -0.55), (x1, 1.55), (x0, 1.55)], color=None, closed=True,
                   fill=tint("accent", 0.72) if n == 0 else tint("ink", 0.93))
            if -2 <= n <= 2:
                name = {0: "F", 1: "gF"}.get(n, f"g^{{{n}}}F")
                a.label(((x0 + x1) / 2, -0.6), name, pos="below", color="accent" if n == 0 else "ink", gap=3)
    for y in (0, 1):
        a.path([(LO - 0.8, y), (HI + 0.8, y)], color="ink", width=0.7)
    for x in range(LO, HI + 1):
        a.path([(x, 0), (x, 1)], color="ink", width=0.7)
        for y in (0, 1):
            a.point((x, y), color="ink", r=1.6)
    for shift, name in ((0, "K"), (STEP, "gK")):
        a.rounded_rect(min(K) + shift - 0.32, -0.32, max(K) + shift + 0.32, 1.32, 0.3, color="ink", width=1.1,
                       dash="solid" if shift == 0 else "dashed")
        a.label((sum(K) / 2 + shift, 1.55), name, pos="above", gap=2)
    for start, y, name in ((min(A), -1.55, "A"), (min(GA), 1.75, "gA")):
        sign = 1 if y > 0 else -1
        a.path([(start - 0.44, y - sign * 0.18), (start - 0.44, y + sign * 0.18)], color="ink", width=0.9)
        a.arrow((start - 0.44, y), (HI + 0.8, y), width=0.9)
        a.label(((start + HI) / 2 + 1.5, y), name, pos="above" if y > 0 else "below", gap=3)
