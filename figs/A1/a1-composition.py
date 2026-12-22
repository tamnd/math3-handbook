"""A1, Chapter 3, fig:composition. The same two maps in two orders on a house.

S = [[1, 1], [0, 1]] is the shear and R = [[0, -1], [1, 0]] the rotation by 90 degrees. Top row: the house, then R,
then S, which is SR = [[1, -1], [1, 0]]. Bottom row: the house, then S, then R, which is RS = [[0, -1], [1, 1]]. The
method: each panel draws the product of the maps so far times the corners of the house, with the picture before it
dashed in grey; the program checks the two products and that they differ.
"""

from c3kit import house, mul, plane

from mhb.figlib import FULL, figure

S = [[1, 1], [0, 1]]
R = [[0, -1], [1, 0]]
I = [[1, 0], [0, 1]]
SR, RS = mul(S, R), mul(R, S)
assert SR == [[1, -1], [1, 0]] and RS == [[0, -1], [1, 1]] and SR != RS
ROWS = [
    [(I, None, "the house"), (R, I, "after $R$"), (SR, R, "after $S$: $SR$")],
    [(I, None, "the house"), (S, I, "after $S$"), (RS, S, "after $R$: $RS$")],
]
WINDOW = (-1.8, 2.2, -0.4, 2.2)


ALT = ("Six grids with axes, each with a shaded house and its door. (a) and (d) show it upright; in the others the "
       "step before is drawn dashed. (b) The house lies on its side, roof to the left. (c) That shape is sheared, "
       "its top pushed to the right. (e) The upright house is sheared to the right. (f) It leans to the upper left.")


@figure("a1-composition", size=(FULL, 3.4), panels=6, cols=3, alt=ALT)
def composition(*panels):
    stages = [s for row in ROWS for s in row]
    for c, (now, prev, words) in zip(panels, stages, strict=True):
        plane(c, window=WINDOW)
        if prev is not None:
            house(c, [[float(x) for x in r] for r in prev], before=True)
        house(c, [[float(x) for x in r] for r in now])
        c.caption = words
