"""D9, Chapter 4, fig:nstb-flip. Nine votes in a row, and the nine votes that a machine reads. The machine reads the
fourth vote wrongly.

The program fixes the profile, changes the fourth vote, and checks that the majority of the true votes is -1 (true)
and the majority of the read votes is 1 (false), so the one wrong vote changes the winner.
"""

from mhb.figlib import figure, style

X = (-1, -1, 1, -1, 1, -1, 1, 1, -1)        # -1 is "true"
WRONG = 3                                   # the fourth vote, counted from 0
Y = X[:WRONG] + (-X[WRONG],) + X[WRONG + 1:]


def maj(v):
    return 1 if sum(v) > 0 else -1


assert [i + 1 for i, t in enumerate(X) if t == -1] == [1, 2, 4, 6, 9]
assert sum(1 for t in Y if t == -1) == 4 and sum(1 for a, b in zip(X, Y) if a != b) == 1
assert maj(X) == -1 and maj(Y) == 1

XS = [0.45 * i for i in range(9)]
ROWS = ((0.75, X, "votes"), (0.0, Y, "read"))

ALT = ("Two rows of nine dots, numbered 1 to 9 above the top row. The top row is labelled votes and the bottom row "
       "read. In the top row the dots 1, 2, 4, 6 and 9 are filled. The bottom row is the same except that dot 4 is "
       "hollow; dot 4 has a ring in both rows. On the right, the top row has Maj_9 = -1 and the bottom row Maj_9 = 1.")


@figure("d9-nstb-flip", size=(4.25, 1.25), alt=ALT)
def flip(c):
    for y, v, name in ROWS:
        c.text((XS[0] - 0.35, y), name, pos="left")
        for i, x in enumerate(XS):
            if i == WRONG:
                c.circle((x, y), 0.13, color="series2", width=1.2)
            c.point((x, y), color="ink", hollow=v[i] == 1, r=2.6)
        c.label((XS[-1] + 0.35, y), rf"\mathrm{{Maj}}_9 = {maj(v)}", pos="right")
    for i, x in enumerate(XS):
        c.label((x, 0.75 + 0.16), str(i + 1), pos="above", size="footnotesize", gap=1.5)
    c.arrow((XS[WRONG], 0.75 - 0.2), (XS[WRONG], 0.2), color="series2", width=style.CTRL)
