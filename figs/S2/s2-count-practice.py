"""S2, Chapter 2, fig:count-practice. Two number lines for the exercises: (a) from 300 to 400 with a tick at each ten, and the letters A, B and C at 320, 370 and 390; (b) from 0 to 1000 with a tick at each hundred, and the letters D, E and F at 300, 650 and 900.

Method: line_with_ticks() with the numbers only at the two ends (and 500 in (b)), so that the child counts the ticks; letter() of s2count puts each letter over its value. The two lines are on one canvas, one over the other, at the same width.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2count import letter
from s2kit import line_with_ticks

L = 11.0
PARTS = (("(a)", 300, 400, 10, {"A": 320, "B": 370, "C": 390}, (300, 400), 2.3),
         ("(b)", 0, 1000, 100, {"D": 300, "E": 650, "F": 900}, (0, 500, 1000), 0.0))


ALT = ("Two number lines, one over the other, with arrows pointing down to ticks. (a) From 300 to 400 with 10 equal "
       "spaces and only the ends numbered: A points to the 2nd tick after 300, B to the 7th and C to the 9th. (b) "
       "From 0 to 1000 with 10 equal spaces and the numbers 0, 500 and 1000: D points to the 3rd tick, E half way "
       "between the 6th and 7th ticks, and F to the 9th tick.")


@figure("s2-count-practice", size=(FULL, 2.0), alt=ALT)
def practice(c):
    kid(c)
    for name, lo, hi, step, marks, named, y in PARTS:
        X = line_with_ticks(c, lo, hi, L / (hi - lo), step, y=y, x0=1.0, labels=False)
        c.label((0.0, y), name, pos="right", size="normalsize", gap=0, math=False)
        for v in named:
            c.label((X(v), y - 0.2), str(v), pos="below", size="normalsize", gap=1.5)
        for t, v in marks.items():
            letter(c, X(v), y, t)
