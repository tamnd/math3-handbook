"""S18, Chapter 1, fig:dbl-timeline (05-dbl-back-in-time.md).

A number line for t = -3..3 hours, with the count 1000 * 2^t above each hour.
"""
from fractions import Fraction
from mhb.figlib import FULL, figure

DX = 1.0
vals = {t: 1000 * Fraction(2) ** t for t in range(-3, 4)}
assert vals[-3] == 125 and vals[3] == 8000 and all(v.denominator == 1 for v in vals.values())


@figure("s18-dbl-timeline", size=(FULL * 0.95, 1.3), alt="A time line from minus 3 to 3 hours with 0 marked now. Above the hours stand 125, 250, 500, 1000, 2000, 4000 and 8000. Arrows above go right with times 2 and left with divided by 2.")
def timeline(c):
    c.number_line(-3.5, 3.5, step=1, y=0, labels=False)
    for t, v in vals.items():
        c.label((t, 0), str(t), pos="below", size="footnotesize")
        c.label((t, 0.25), str(v), pos="above", size="footnotesize", color="accent" if t == 0 else "ink")
    c.arrow((0.2, 1.05), (2.8, 1.05), color="accent", label=r"\times 2 \text{ each hour}", pos="above", at=0.5)
    c.arrow((-0.2, 1.05), (-2.8, 1.05), color="muted", label=r"\div 2 \text{ each hour}", pos="above", at=0.5)
    c.text((0, -0.55), "now", pos="below", size="footnotesize")
