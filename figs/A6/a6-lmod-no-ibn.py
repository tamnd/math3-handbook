"""A6, Chapter 1, fig:lmod-no-ibn. The four shift maps that give R = End(V) isomorphic to R^2.

The middle row is the basis v0, ..., v7 of V. Above it, the first four basis vectors once more, as the source of
s1 (to the even vectors) and s2 (to the odd ones). Below it, the first four basis vectors as the target of t1 (from
the even vectors) and t2 (from the odd ones). The program builds the four maps on the basis v0, ..., v63 and checks
the relations t1 s1 = 1, t2 s2 = 1, t1 s2 = 0, t2 s1 = 0 and s1 t1 + s2 t2 = 1 on the vectors where they are defined.
"""

from mhb.figlib import FULL, figure

N = 64


def s1(i):
    return 2 * i


def s2(i):
    return 2 * i + 1


def t1(j):
    return j // 2 if j % 2 == 0 else None     # None stands for the vector 0


def t2(j):
    return j // 2 if j % 2 == 1 else None


assert all(t1(s1(i)) == i and t2(s2(i)) == i for i in range(N // 2))       # t1 s1 = t2 s2 = 1
assert all(t1(s2(i)) is None and t2(s1(i)) is None for i in range(N // 2))  # t1 s2 = t2 s1 = 0
for j in range(N):   # s1 t1 + s2 t2 = 1: exactly one of the two terms is v_j, the other is 0
    parts = [s(t(j)) for s, t in ((s1, t1), (s2, t2)) if t(j) is not None]
    assert parts == [j]

ALT = ("Three rows of dots. The middle row has eight dots v0 to v7. The top row has four dots v0 to v3, each above "
       "the gap between two neighbours of the middle row; from each top dot v_i a solid arrow labelled s1 goes down "
       "to v_2i and a dashed arrow labelled s2 goes down to v_2i+1. The bottom row repeats the top row, with solid "
       "arrows t1 from the even dots and dashed arrows t2 from the odd dots of the middle row down to v_i.")

TOP, MID, BOT = 1.6, 0.0, -1.6


@figure("a6-lmod-no-ibn", size=(FULL, 2.3), alt=ALT)
def no_ibn(c):
    for j in range(8):
        c.point((j, MID), f"v_{j}", pos="right", r=2.0)
    for i in range(4):
        x = 2 * i + 0.5
        c.point((x, TOP), f"v_{i}", pos="above", r=2.0)
        c.point((x, BOT), f"v_{i}", pos="below", r=2.0)
        for f, g, dash in ((s1, t1, "solid"), (s2, t2, "dashed")):
            j = f(i)
            assert g(j) == i
            c.arrow((x + 0.12 * (j - x), TOP - 0.18), (j - 0.12 * (j - x), MID + 0.22), color="accent",
                    width=0.8, dash=dash)
            c.arrow((j - 0.12 * (j - x), MID - 0.22), (x + 0.12 * (j - x), BOT + 0.18), color="ink",
                    width=0.8, dash=dash)
    c.label((0.05, (TOP + MID) / 2), "s_1", pos="left", color="accent", size="footnotesize")
    c.label((1.0, (TOP + MID) / 2), "s_2", pos="right", color="accent", size="footnotesize")
    c.label((0.05, (MID + BOT) / 2), "t_1", pos="left", size="footnotesize")
    c.label((1.0, (MID + BOT) / 2), "t_2", pos="right", size="footnotesize")
    c.text((-1.2, TOP), r"$V$", pos="left")
    c.text((-1.2, MID), r"$V$", pos="left")
    c.text((-1.2, BOT), r"$V$", pos="left")
