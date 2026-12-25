"""A10, Chapter 11, fig:tria-quotients. Three nested subspaces and their three quotients, on one basis.

The program checks that the basis of Z/X is the disjoint union of the bases of Y/X and Z/Y.
"""

from mhb.figlib import FULL, figure

X, Y, Z = set(range(1, 3)), set(range(1, 4)), set(range(1, 6))
P, Q, R = Y - X, Z - Y, Z - X
assert X < Y < Z and R == P | Q and not P & Q and (len(X), len(Y), len(Z)) == (2, 3, 5)
ROWS = [("X", X), ("Y", Y), ("Z", Z), ("P = Y/X", P), ("R = Z/X", R), ("Q = Z/Y", Q)]

ALT = ("A table with six rows and the columns e1 to e5. The rows X, Y and Z have gray boxes in the columns 1 to 2, 1 "
       "to 3 and 1 to 5. The row P = Y/X has a colored box in the column 3, the row R = Z/X in the columns 3 to 5, "
       "and the row Q = Z/Y in the columns 4 and 5.")
W, H = 1.5, 0.62


@figure("a10-tria-quotients", size=(0.85 * FULL, 2.3), alt=ALT)
def quotients(c):
    for k, (name, s) in enumerate(ROWS):
        y = -k * H - (0.3 if k > 2 else 0)
        for i in range(1, 6):
            box = [((i - 1) * W, y), (i * W - 0.08, y), (i * W - 0.08, y - H + 0.1), ((i - 1) * W, y - H + 0.1)]
            if i in s:
                strong = k > 2
                c.region(box, color="accent" if strong else "muted", k=0.55 if strong and i > 3 else 0.78,
                         edge="accent" if strong else "muted", width=0.6)
            else:
                c.polygon(box, color="light", width=0.5)
        c.label((-0.25, y - H / 2 + 0.05), name, pos="left", size="small")
    for i in range(1, 6):
        c.label(((i - 0.5) * W - 0.04, 0.08), f"e_{i}", pos="above", size="small", color="muted")
