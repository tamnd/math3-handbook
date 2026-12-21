"""D4, Chapter 6, fig:drch-bad-sets. A pair with many common neighbors and a pair with few, and their chances.

Each panel shows a pair S = {u, v} above a row Y of 12 vertices, with the edges from u and from v. The set S lies in
the common neighborhood of T exactly when every vertex of T lies in N(S). For t = 2 vertices of Y chosen uniformly
with repetition this has probability (|N(S)|/12)^2. The method: the program builds the two neighborhoods, counts the
common neighbors, and checks the probabilities 1/4 and 1/36 with fractions.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

N = 12
CASES = [(set(range(0, 9)), set(range(3, 12))), (set(range(0, 7)), set(range(5, 12)))]
COMMON = [nu & nv for nu, nv in CASES]
assert [len(c) for c in COMMON] == [6, 2]
PROB = [F(len(c), N) ** 2 for c in COMMON]
assert PROB == [F(1, 4), F(1, 36)]

U, V = (3.5, 1.0), (7.5, 1.0)

ALT = ("Two drawings. Each has two dots u and v at the top and a row of 12 dots below, with edges from u and from v "
       "to the row. (a) u and v share 6 neighbors, which are colored. (b) u and v share only 2 neighbors, which are "
       "colored.")


def draw(cv, i):
    nu, nv = CASES[i]
    for y in range(N):
        on = y in COMMON[i]
        if y in nu:
            cv.segment(U, (y, 0), color="accent" if on else "light", width=style.CURVE if on else style.CTRL)
        if y in nv:
            cv.segment(V, (y, 0), color="accent" if on else "light", width=style.CURVE if on else style.CTRL)
        cv.point((y, 0), color="accent" if on else "muted", r=2.4 if on else 1.8)
    cv.point(U, color="ink", r=2.6)
    cv.point(V, color="ink", r=2.6)
    cv.label(U, "u", pos="above")
    cv.label(V, "v", pos="above")


@figure("d4-drch-bad-sets", size=(FULL, 2.0), panels=2, alt=ALT)
def bad_sets(a, b):
    draw(a, 0)
    a.caption = r"$\lvert N(S) \rvert = 6$, chance $1/4$"
    draw(b, 1)
    b.caption = r"$\lvert N(S) \rvert = 2$, chance $1/36$"
