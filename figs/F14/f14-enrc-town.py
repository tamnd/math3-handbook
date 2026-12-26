"""F14, Chapter 7, fig:enrc-town. Four points with one-way streets and the table of the best trips.

The program computes the best trips by the closure under the triangle inequality (Floyd and Warshall).
"""

from math import inf

from mhb.figlib import FULL, figure

from _f14 import Diagram

P = "abcd"
W = {("a", "b"): 2, ("b", "c"): 3, ("c", "d"): 1, ("d", "a"): 5, ("a", "c"): 7, ("c", "a"): 9}
T = {(x, y): 0 if x == y else W.get((x, y), inf) for x in P for y in P}
for y in P:
    for x in P:
        for z in P:
            T[x, z] = min(T[x, z], T[x, y] + T[y, z])
assert [[T[x, y] for y in P] for x in P] == [[0, 2, 5, 6], [9, 0, 3, 4], [6, 8, 0, 1], [5, 7, 10, 0]]
SLOW = [e for e in W if T[e] < W[e]]
assert SLOW == [("a", "c"), ("c", "a")]

ALT = ("Left: a square with the corners a at the top left, b at the top right, c at the bottom right and d at the "
       "bottom left. Arrows go around it: a to b with 2, b to c with 3, c to d with 1, d to a with 5. Two dashed bent "
       "arrows join a and c: a to c with 7 and c to a with 9. Right: a table with the rows and columns a, b, c, d. The "
       "rows are 0, 2, 5, 6, then 9, 0, 3, 4, then 6, 8, 0, 1, then 5, 7, 10, 0. The entry 5 in row a, column c and "
       "the entry 6 in row c, column a are shaded.")


@figure("f14-enrc-town", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), alt=ALT)
def town(a, b):
    d = Diagram(a)
    s = 2.8
    for key, p in zip(P, ((0, s), (s, s), (s, 0), (0, 0))):
        d.obj(key, p, key)
    for (x, y), w in W.items():
        slow = (x, y) in SLOW
        d.arr(x, y, str(w), bend=0.16 if slow else 0.0, color="muted" if slow else "ink",
              dash="dashed" if slow else "solid")
    h = 0.62
    for i, x in enumerate(P):
        b.label((-h, -i * h), x, pos="center", size="small", color="series1")
        b.label((i * h, h), x, pos="center", size="small", color="series1")
        for j, y in enumerate(P):
            if (x, y) in SLOW:
                b.region([(j * h + u * h / 2, -i * h + v * h / 2) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                         color="accent", k=0.75)
            b.label((j * h, -i * h), str(T[x, y]), pos="center", size="small")
    b.segment((-1.5 * h, h / 2), (3.5 * h, h / 2), color="muted", width=0.5)
    b.segment((-h / 2, 1.5 * h), (-h / 2, -3.5 * h), color="muted", width=0.5)
