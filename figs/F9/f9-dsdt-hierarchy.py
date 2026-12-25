"""F9, Chapter 11, fig:dsdt-hierarchy. The Borel levels and the projective classes."""

from mhb.figlib import FULL, figure, tint

UP, DOWN, MID = 1.0, -1.0, 0.0
BOREL = {1: 0.0, 2: 1.9, 3: 3.8}
DOTS, ALPHA, LIMIT = 5.2, 6.6, 8.2
PROJ = {1: 10.0, 2: 12.2}
assert LIMIT < PROJ[1] < PROJ[2]

ALT = ("Two rows of classes from left to right. The upper row has Sigma zero 1, 2, 3, dots, Sigma zero alpha, and "
       "the lower row has the Pi classes. Lines go from the classes of the levels 1 and 2 to both classes in the "
       "next column. A shaded box with the name \"Borel sets\" contains these columns. Two lines go from the box to "
       "Sigma one 1 above and Pi one 1 below. Lines go from these to Sigma one 2 and Pi one 2, then come dots.")


@figure("f9-dsdt-hierarchy", size=(FULL * 0.98, 2.1), alt=ALT)
def hierarchy(c):
    c.polygon([(-0.8, -1.75), (LIMIT, -1.75), (LIMIT, 1.75), (-0.8, 1.75)], color="accent", width=0.8,
              fill=tint("accent", 0.92))
    c.text((3.7, 1.75), "Borel sets", pos="above", size="footnotesize", color="accent", gap=4)
    gap = 0.48

    def cross(x0, x1):
        for a in (UP, DOWN):
            for b in (UP, DOWN):
                c.segment((x0 + gap, a), (x1 - gap, b), color="muted", width=0.7)

    cross(BOREL[1], BOREL[2])
    cross(BOREL[2], BOREL[3])
    cross(PROJ[1], PROJ[2])
    for n, x in BOREL.items():
        c.label((x, UP), r"\symbf{\Sigma}^0_%d" % n, pos="center", size="footnotesize")
        c.label((x, DOWN), r"\symbf{\Pi}^0_%d" % n, pos="center", size="footnotesize")
    c.label((ALPHA, UP), r"\symbf{\Sigma}^0_\alpha", pos="center", size="footnotesize")
    c.label((ALPHA, DOWN), r"\symbf{\Pi}^0_\alpha", pos="center", size="footnotesize")
    for x in (DOTS, 7.55):
        for y in (UP, DOWN):
            c.label((x, y), r"\cdots", pos="center", size="footnotesize")
    for y in (UP, DOWN):
        c.segment((LIMIT, MID), (PROJ[1] - gap, y), color="muted", width=0.7)
        c.label((PROJ[2] + 1.1, y), r"\cdots", pos="center", size="footnotesize")
    for n, x in PROJ.items():
        c.label((x, UP), r"\symbf{\Sigma}^1_%d" % n, pos="center", size="footnotesize")
        c.label((x, DOWN), r"\symbf{\Pi}^1_%d" % n, pos="center", size="footnotesize")
    c.text((PROJ[1], UP + 0.4), "analytic", pos="above", size="scriptsize", gap=2)
    c.text((PROJ[1], DOWN - 0.4), "coanalytic", pos="below", size="scriptsize", gap=2)
