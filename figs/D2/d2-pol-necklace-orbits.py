"""D2, Chapter 10, fig:pol-necklace-orbits. The 16 binary words of length 4 in the 6 orbits of the turns.

The method: the program applies the four turns of C_4 to the 16 binary words of length 4, groups the words into
orbits, and finds for the least word of each orbit the turns that fix it. It checks that there are 6 orbits, and that
for each orbit the size times the number of fixing turns is 4, as the orbit-stabilizer theorem says.
"""

from itertools import product

from mhb.figlib import FULL, figure, style

WORDS = ["".join(w) for w in product("01", repeat=4)]


def turn(w, r):
    return w[-r:] + w[:-r] if r else w


ORBITS = sorted({tuple(sorted({turn(w, r) for r in range(4)})) for w in WORDS})
assert len(ORBITS) == 6 and sum(len(o) for o in ORBITS) == 16
STAB = [[r for r in range(4) if turn(o[0], r) == o[0]] for o in ORBITS]
assert all(len(o) * len(s) == 4 for o, s in zip(ORBITS, STAB))
assert [len(o) for o in ORBITS] == [1, 4, 4, 2, 4, 1]

ALT = ("Six columns of binary words of length 4, drawn as rows of four beads, black for 1 and white for 0. The "
       "columns hold 1, 4, 4, 2, 4 and 1 words, the orbits of 0000, 0001, 0011, 0101, 0111 and 1111. Above each "
       "column is its size. Below it are the turns that fix its first word: all four for 0000 and 1111, the "
       "identity and the half turn for 0101, and only the identity for the three coloured columns of size 4.")


def stab_label(s):
    if len(s) == 4:
        return "C_4"
    return r"\{" + ", ".join(rf"\rho^{r}" for r in s) + r"\}"


@figure("d2-pol-necklace-orbits", size=(FULL, 1.9), alt=ALT)
def orbits(c):
    for k, (o, s) in enumerate(zip(ORBITS, STAB)):
        x = 1.6 * k
        col = "series1" if len(s) == 1 else "ink"
        c.label((x + 0.45, 0.55), str(len(o)), pos="center", size="footnotesize", color=col)
        for j, w in enumerate(o):
            y = -0.42 * j
            for i, b in enumerate(w):
                c.circle((x + 0.3 * i, y), 0.1, color=col, width=style.VECTOR, fill=col if b == "1" else "white")
        c.label((x + 0.45, -1.95), stab_label(s), pos="center", size="scriptsize", color=col)
