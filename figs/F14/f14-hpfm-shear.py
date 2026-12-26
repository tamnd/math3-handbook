"""F14, Chapter 4, fig:hpfm-shear. The shear (x, y) ↦ (x, x + y) on Z/5 x Z/5.

Each cell of the right square has the colour and the number y of the cell that is sent to it. The program checks that
the map is a bijection, and that (x, y) ↦ (x, xy) on Z/5 with multiplication is not.
"""

from mhb.figlib import FULL, figure

N = 5
shear = {(x, y): (x, (x + y) % N) for x in range(N) for y in range(N)}
assert len(set(shear.values())) == N * N
assert len({(x, x * y % N) for x in range(N) for y in range(N)}) < N * N
TINT = (0.92, 0.74, 0.56, 0.3, 0.0)                    # how light the colour of the row y is

ALT = ("Two squares of 5 by 5 cells with an arrow beta from the left one to the right one. In the left square the row y "
       "has one colour and the number y in each cell, from 0 at the bottom to 4 at the top. In the right square the "
       "column x is moved up by x cells, with a return at the bottom: the columns read from the bottom 0 1 2 3 4, then 4 "
       "0 1 2 3, then 3 4 0 1 2, then 2 3 4 0 1, then 1 2 3 4 0.")
columns = [[y for h in range(N) for y in range(N) if shear[x, y] == (x, h)] for x in range(N)]
assert columns == [[0, 1, 2, 3, 4], [4, 0, 1, 2, 3], [3, 4, 0, 1, 2], [2, 3, 4, 0, 1], [1, 2, 3, 4, 0]]


@figure("f14-hpfm-shear", size=(FULL, 2.3), alt=ALT)
def shear_picture(a):
    def square(x0, place, name):
        for (x, y) in shear:
            u, v = place[x, y]
            p = [(x0 + u, v), (x0 + u + 1, v), (x0 + u + 1, v + 1), (x0 + u, v + 1)]
            a.region(p, color="accent", k=TINT[y])
            a.polygon(p, color="muted", width=0.4)
            a.label((x0 + u + 0.5, v + 0.5), str(y), pos="center", size="footnotesize",
                    color="white" if TINT[y] < 0.5 else "ink")
        for i in range(N):
            a.label((x0 + i + 0.5, -0.35), str(i), pos="center", size="footnotesize", color="muted")
            a.label((x0 - 0.3, i + 0.5), str(i), pos="center", size="footnotesize", color="muted")
        a.label((x0 + N / 2, -0.95), name, pos="center", size="small")

    square(0.0, {p: p for p in shear}, "(x, y)")
    a.arrow((5.6, N / 2), (7.1, N / 2))
    a.label((6.35, N / 2), r"\beta", pos="above", size="small", gap=4.0)
    square(8.0, shear, "(x, x + y)")
