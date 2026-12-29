"""F10, Chapter 2, fig:gtop-opening. Three facts about covers of an interval by open intervals.

(a) The intervals U_1 = (0, 1.8), U_2 = (1.2, 3) and U_3 = (2.4, 4) cover U = (0, 4). (b) Their intersections with
V = (0.6, 2) cover V; U_3 misses V and gives nothing. (c) Each U_i is covered by two smaller intervals, and the six
together cover U. The program checks the three unions.
"""

from mhb.figlib import FULL, figure

from _gtop import bar, covers, meet

U = (0.0, 4.0)
COVER = {"U_1": (0.0, 1.8), "U_2": (1.2, 3.0), "U_3": (2.4, 4.0)}
V = (0.6, 2.0)
FINER = {"U_{11}": (0.0, 1.0), "U_{12}": (0.7, 1.8), "U_{21}": (1.2, 2.2), "U_{22}": (2.0, 3.0),
         "U_{31}": (2.4, 3.3), "U_{32}": (3.2, 4.0)}

assert covers(COVER.values(), U)
RESTRICTED = {k: meet(i, V) for k, i in COVER.items()}
assert RESTRICTED["U_3"] is None
assert covers([i for i in RESTRICTED.values() if i], V)
for k, i in COVER.items():  # U_k is covered by U_{k1} and U_{k2}
    assert covers([FINER[k[:2] + "{" + k[2] + j + "}"] for j in "12"], i)
assert covers(FINER.values(), U)

ALT = ("Three panels of open intervals drawn as thick bars with hollow ends. Left: the interval U from 0 to 4 at the "
       "bottom and three overlapping intervals U 1, U 2, U 3 above it. Middle: an interval V and above it the two "
       "pieces of U 1 and U 2 inside V. Right: U at the bottom and six shorter intervals above it, two inside each "
       "U i.")

ROW = 0.62


@figure("f10-gtop-opening", size=(FULL, 1.35), panels=3, alt=ALT)
def opening(a, b, c):
    bar(a, *U, 0.0, "U", color="ink", pos="below")
    bar(a, *COVER["U_1"], ROW, "U_1")
    bar(a, *COVER["U_3"], ROW, "U_3")
    bar(a, *COVER["U_2"], 2 * ROW, "U_2")
    a.view(-0.3, 4.3, -0.55, 2 * ROW + 0.45)
    a.caption = "a cover of $U$"

    bar(b, *V, 0.0, "V", color="ink", pos="below")
    bar(b, *RESTRICTED["U_1"], ROW, r"U_1 \cap V")
    bar(b, *RESTRICTED["U_2"], 2 * ROW, r"U_2 \cap V")
    b.view(-0.3, 4.3, -0.55, 2 * ROW + 0.45)
    b.caption = "the cover restricts to $V$"

    bar(c, *U, 0.0, "U", color="ink", pos="below")
    for k in ("U_{11}", "U_{21}", "U_{31}"):
        bar(c, *FINER[k], ROW, k)
    for k in ("U_{12}", "U_{22}", "U_{32}"):
        bar(c, *FINER[k], 2 * ROW, k)
    c.view(-0.3, 4.3, -0.55, 2 * ROW + 0.45)
    c.caption = "covers of the members"
