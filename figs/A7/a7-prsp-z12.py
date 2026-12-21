"""A7, Chapter 1, fig:prsp-z12. The elements of Z/12 placed by their values at the two points of Spec Z/12.

The element a goes to the spot (a mod 2, a mod 3). The program checks that each spot gets two elements that differ by
6, as the Chinese remainder theorem says, and that the nilpotents of Z/12 are 0 and 6, the two elements of the spot
(0, 0).
"""

from mhb.figlib import WIDE, figure, tint

SPOTS = {}
for a in range(12):
    SPOTS.setdefault((a % 2, a % 3), []).append(a)
assert len(SPOTS) == 6 and all(len(v) == 2 and v[1] - v[0] == 6 for v in SPOTS.values())
NIL = [a for a in range(12) if pow(a, 4, 12) == 0]
assert NIL == [0, 6] == SPOTS[(0, 0)]

ALT = ("A grid of two columns and three rows. The columns are the values 0 and 1 of a mod 2, the rows the values 0, 1 "
       "and 2 of a mod 3. Each cell holds two numbers: 0 and 6 in the cell (0, 0), which is shaded, then 4 and 10, 2 "
       "and 8 in the first column, and 3 and 9, 1 and 7, 5 and 11 in the second.")

COL = "accent"
W, H = 1.3, 0.55


@figure("a7-prsp-z12", size=(WIDE * 0.6, 2.0), alt=ALT)
def z12(c):
    for (u, v), els in SPOTS.items():
        x0, y0 = u * W, v * H
        if els == NIL:
            c.region([(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)], color=COL, k=0.75)
        c.polygon([(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)], color="muted", width=0.5)
        c.label((x0 + W / 2, y0 + H / 2), f"{els[0]},\\ {els[1]}", pos="center", size="footnotesize")
    for u in range(2):
        c.label((u * W + W / 2, 0), str(u), pos="below", size="footnotesize")
    for v in range(3):
        c.label((0, v * H + H / 2), str(v), pos="left", size="footnotesize")
    c.label((W, -0.35), r"a \bmod 2", pos="below", size="footnotesize")
    c.label((-0.35, 1.5 * H), r"a \bmod 3", pos="left", size="footnotesize")
