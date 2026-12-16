"""S24, Chapter 3, fig:ieq-triangle-steps (03-ieq-triangle.md).

Two walks on the number line, each a step a followed by a step b. Top: a = 3 and b = 2 point the same way, and the
walk ends at |a + b| = 5 = |a| + |b|. Bottom: a = 3 and b = -5 point opposite ways, so the second step walks back,
and the walk ends at -2, with |a + b| = 2 < |a| + |b| = 8.
"""
from mhb.figlib import WIDE, figure

for a, b in ((3, 2), (3, -5)):
    assert abs(a + b) <= abs(a) + abs(b)
assert abs(3 + 2) == 5 and abs(3 - 5) == 2

ALT = ("Two number lines from minus 4 to 6, one above the other. On the top line, an arrow from 0 to 3 labelled a = 3 "
       "and then an arrow from 3 to 5 labelled b = 2, both to the right; a dot at 5, and the text |a + b| = 5 = |a| + "
       "|b|. On the bottom line, an arrow from 0 to 3 labelled a = 3, then an arrow back from 3 to minus 2 labelled "
       "b = -5; a dot at minus 2, and the text |a + b| = 2 < |a| + |b| = 8.")


@figure("s24-ieq-triangle-steps", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def steps(c):
    for y, b, text in ((2.2, 2, r"|a + b| = 5 = |a| + |b|"), (0.0, -5, r"|a + b| = 2 < |a| + |b| = 8")):
        c.number_line(-4, 6, y=y)
        c.arrow((0, y + 0.35), (3, y + 0.35), color="accent", label=r"a = 3", pos="above", at=0.5)
        c.arrow((3, y + 0.8), (3 + b, y + 0.8), color="ink", label=rf"b = {b}", pos="above", at=0.5)
        c.helper((3, y + 0.35), (3, y + 0.8))
        c.point((3 + b, y), color="accent", r=2.4)
        c.label((6.8, y + 0.3), text, pos="right", size="footnotesize")
