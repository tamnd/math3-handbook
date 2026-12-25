"""D5, Chapter 9, fig:rmc-majority. The four votes for the coefficient of x_1 x_2 in ex:rmc-vote.

The word of x_1 x_2 + x_1 x_4 + x_3 is sent and the letter at (0, 1, 1, 0) is wrong. Each square is a subcube with the
free coordinates x_1 and x_2. The program computes the four sums.
"""

from mhb.figlib import FULL, figure, tint


def f(x1, x2, x3, x4):
    return (x1 * x2 + x1 * x4 + x3) % 2


BAD = (0, 1, 1, 0)
BLOCKS = [(0, 0), (1, 0), (0, 1), (1, 1)]  # the pairs (x_3, x_4) in the order of the point numbers
Y = {(x1, x2, x3, x4): (f(x1, x2, x3, x4) + ((x1, x2, x3, x4) == BAD)) % 2
     for x4 in (0, 1) for x3 in (0, 1) for x2 in (0, 1) for x1 in (0, 1)}
assert "".join(map(str, Y.values())) == "0001110001001011"
VOTES = [sum(v for x, v in Y.items() if x[2:] == b) % 2 for b in BLOCKS]
assert VOTES == [1, 0, 1, 1]

ALT = ("Four squares side by side for the pairs (x3, x4) = 00, 10, 01, 11. Each corner is a point with x1 to the right "
       "and x2 upwards, and filled corners are received letters 1. The first square has one filled corner, the second two, "
       "the third one and the fourth three. The upper left corner of the second square is marked as wrong. The votes are "
       "1, 0, 1 and 1.")


@figure("d5-rmc-majority", size=(FULL, 1.9), alt=ALT)
def draw(c):
    for i, b in enumerate(BLOCKS):
        ox = 2.3 * i
        c.polygon([(ox, 0), (ox + 1, 0), (ox + 1, 1), (ox, 1)], color="muted", width=0.6,
                  fill=tint("accent", 0.85))
        for x2 in (0, 1):
            for x1 in (0, 1):
                on = Y[x1, x2, *b]
                c.point((ox + x1, x2), color="ink", r=2.6, hollow=not on)
        if b == BAD[2:]:
            c.circle((ox + BAD[0], BAD[1]), 0.17, color="accent", width=1.2)
            c.text((ox + BAD[0], 1.22), "wrong letter", pos="above", size="scriptsize", color="accent")
        c.label((ox + 0.5, 0.5), f"b = ({b[0]}, {b[1]})", pos="center", size="scriptsize", gap=0)
        c.text((ox + 0.5, -0.4), f"vote {VOTES[i]}", pos="center", size="footnotesize")
    ox = -1.35
    c.arrow((ox, 0), (ox + 0.55, 0), color="ink", width=0.6)
    c.arrow((ox, 0), (ox, 0.55), color="ink", width=0.6)
    c.label((ox + 0.55, 0), "x_1", pos="right", size="scriptsize", gap=1.5)
    c.label((ox, 0.55), "x_2", pos="above", size="scriptsize", gap=1.5)
