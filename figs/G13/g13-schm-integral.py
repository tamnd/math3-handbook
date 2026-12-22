"""G13, Chapter 3, fig:schm-integral. Four schemes in the plane: integral, reduced and reducible, irreducible with a nilpotent
function, and neither.

An equation is stored as its factors with multiplicities. It is reduced when all multiplicities are 1 and irreducible when it
has one factor. The program draws a factor with multiplicity 2 as a thick band.
"""

from mhb.figlib import FULL, figure, tint

L = 1.25
AXIS_X, AXIS_Y = [(-L, 0), (L, 0)], [(0, -L), (0, L)]
PARABOLA = [(x, x * x * 1.5 - 1.1) for x in (-L + 2 * L * i / 60 for i in range(61))]
SCHEMES = [("y = x^2", [(PARABOLA, 1)]), ("xy = 0", [(AXIS_X, 1), (AXIS_Y, 1)]), ("y^2 = 0", [(AXIS_X, 2)]),
           ("xy^2 = 0", [(AXIS_Y, 1), (AXIS_X, 2)])]
KIND = [(len(f) == 1, all(m == 1 for _, m in f)) for _, f in SCHEMES]         # irreducible, reduced
assert KIND == [(True, True), (False, True), (True, False), (False, False)]

ALT = ("Four small pictures. A parabola. The two axes of the plane as a cross. A horizontal line with a thick band around it. A "
       "cross, where the horizontal line has a thick band and the vertical line has none.")


@figure("g13-schm-integral", size=(FULL, 1.5), panels=4, cols=4, alt=ALT)
def four(*cs):
    for c, (name, factors) in zip(cs, SCHEMES):
        c.polygon([(-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5)], color="muted", width=0.4)
        for pts, m in factors:
            if m == 2:
                c.segment(*pts, color=tint("accent", 0.6), width=7.0)
        for pts, m in factors:
            c.curve(pts, width=1.2)
        c.label((0, -1.5), name, pos="below", size="small", gap=5)
