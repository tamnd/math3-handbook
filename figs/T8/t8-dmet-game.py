"""T8, Chapter 11, fig:dmet-game. Two rounds of Schmidt's game for alpha = beta = 1/2.

Alice moves away from z twice, and Bob goes back as far as he can. The program plays the moves with exact fractions and checks that
the last interval of Bob does not meet the forbidden interval, of radius gamma rho/2 with gamma = 1/4 and rho = 1.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

Z, C = Fr(1, 10), Fr(1, 8)
HALF = Fr(1, 2)
center, radius = Fr(0), Fr(1)
MOVES = [("B_0", center, radius)]
for k in (1, 2):
    side = -1 if Z >= center else 1
    center, radius = center + side * (1 - HALF) * radius, radius * HALF
    MOVES.append((f"A_{k}", center, radius))
    center, radius = center - side * (1 - HALF) * radius, radius * HALF
    MOVES.append((f"B_{k}", center, radius))
for (_, x, r), (_, y, s) in zip(MOVES, MOVES[1:]):
    assert s == r / 2 and x - r <= y - s and y + s <= x + r
assert MOVES[2][1] + MOVES[2][2] > Z - C
assert abs(MOVES[4][1] - Z) - MOVES[4][2] > C

ALT = ("Five rows from top to bottom with the intervals B0, A1, B1, A2 and B2, each half as long as the one before it. A dark vertical band "
       "round the point z crosses all rows. Alice takes the left half of each interval, and Bob the right half. The interval B1 still "
       "touches the band, and B2 has a clear distance from it.")


@figure("t8-dmet-game", size=(5.0, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.45, 1.75, -4.55, 0.95)
    z, r = float(Z), float(C)
    c.region([(z - r, -4.4), (z + r, -4.4), (z + r, 0.4), (z - r, 0.4)], color="ink", k=0.6)
    c.label((z, 0.4), "z", pos="above")
    c.segment((z, -4.4), (z, 0.4), color="ink", width=0.4, dash="dashed")
    for k, (name, x, s) in enumerate(MOVES):
        x, s = float(x), float(s)
        color = "series1" if name[0] == "B" else "series2"
        if k + 1 < len(MOVES):
            y, t = float(MOVES[k + 1][1]), float(MOVES[k + 1][2])
            for e in (y - t, y + t):
                c.segment((e, -k), (e, -k - 1), color="muted", width=0.4, dash="dotted")
        c.segment((x - s, -k), (x + s, -k), color=color, width=1.8)
        for e in (x - s, x + s):
            c.tick((e, -k), length=5, color=color, width=0.9)
        c.label((-1.08, -k), name, pos="left", color=color)
        c.text((1.12, -k), "Bob" if name[0] == "B" else "Alice", pos="right", color=color, size="footnotesize")
