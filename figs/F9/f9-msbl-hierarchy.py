"""F9, Chapter 10, fig:msbl-hierarchy. The ladder of the large cardinals of the chapter."""

from mhb.figlib import FULL, figure

STEPS = [
    ("one inaccessible cardinal", "a model with all projective sets measurable"),
    ("one measurable cardinal", "analytic games are determined"),
    ("infinitely many Woodin cardinals", "projective games are determined"),
    ("one supercompact cardinal", "all sets of reals in L(R) are measurable"),
]
STEP = 0.85
WALL = len(STEPS) * STEP

ALT = ("A vertical ladder with four steps. From the bottom to the top the names on the left are: one inaccessible "
       "cardinal, one measurable cardinal, infinitely many Woodin cardinals, one supercompact cardinal. On the right "
       "are: a model with all projective sets measurable, analytic games are determined, projective games are determined, "
       "all sets of reals in L(R) are measurable. Above the ladder is a thick line with the words \"no embedding of V "
       "into V\".")


@figure("f9-msbl-hierarchy", size=(FULL * 0.98, 2.3), alt=ALT)
def hierarchy(c):
    w = 0.45
    for x in (-w, w):
        c.segment((x, -0.4), (x, WALL - 0.15), color="ink", width=1.0)
    for k, (name, gives) in enumerate(STEPS):
        y = k * STEP
        c.segment((-w, y), (w, y), color="accent", width=1.6)
        c.text((-w, y), name, pos="left", size="footnotesize", gap=6)
        c.text((w, y), gives, pos="right", size="footnotesize", gap=6)
    c.segment((-3.2, WALL), (3.2, WALL), color="ink", width=2.6)
    c.text((0, WALL), "no embedding of V into V", pos="above", size="footnotesize", gap=5)
