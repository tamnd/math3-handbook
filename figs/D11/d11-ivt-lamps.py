"""D11, Chapter 2, fig:ivt-lamps. A row of ten lamps, and a move that switches three neighbouring lamps.

The lamps are numbered 1 to 10 and drawn in three shades by the remainder of their number on division by 3. A
filled circle is a lamp that is on. The method: the program applies the move to the lamps 4, 5 and 6, and checks
that it switches exactly one lamp of each remainder, so that the parities of the three counts of lamps that are on
all change together.
"""

from mhb.figlib import FULL, figure, tint

N = 10
BEFORE = [1, 0, 0, 1, 1, 0, 0, 0, 1, 0]
MOVE = (4, 5, 6)
AFTER = [b ^ (1 if k + 1 in MOVE else 0) for k, b in enumerate(BEFORE)]
assert sorted(m % 3 for m in MOVE) == [0, 1, 2]


def counts(row):
    return [sum(row[k] for k in range(N) if (k + 1) % 3 == r) for r in range(3)]


CB, CA = counts(BEFORE), counts(AFTER)
assert all((a - b) % 2 == 1 for a, b in zip(CA, CB))
assert (CB[0] + CB[1]) % 2 == (CA[0] + CA[1]) % 2 and (CB[1] + CB[2]) % 2 == (CA[1] + CA[2]) % 2

SHADE = {1: 0.85, 2: 0.6, 0: 0.35}
D = 0.45
ALT = ("Two rows of ten numbered squares, one above the other, each square holding a lamp drawn as a circle, filled "
       "when the lamp is on. The squares are in three shades by the remainder of the number on division by 3. In the "
       "top row the lamps 1, 4, 5 and 9 are on. A bracket marks the lamps 4, 5 and 6, and in the bottom row the "
       "lamps 1, 6 and 9 are on.")


@figure("d11-ivt-lamps", size=(FULL, 1.45), alt=ALT)
def lamps(c):
    for r, row in enumerate((BEFORE, AFTER)):
        y = -r * 1.0
        for k, on in enumerate(row):
            x = k * D
            c.polygon([(x, y), (x + D, y), (x + D, y + D), (x, y + D)], color="ink", width=0.4,
                      fill=tint("accent", SHADE[(k + 1) % 3]))
            c.circle((x + D / 2, y + D / 2), 0.13, color="ink", width=0.6, fill="ink" if on else "white")
            if r == 0:
                c.label((x + D / 2, y + D), str(k + 1), pos="above", size="footnotesize", gap=1)
        c.text((N * D + 0.25, y + D / 2), "before" if r == 0 else "after", pos="right", size="footnotesize")
    c.brace((MOVE[-1] * D, -0.08), ((MOVE[0] - 1) * D, -0.08), "one move", math=False, size="footnotesize")
