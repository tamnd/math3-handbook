"""G14, Chapter 2, fig:cech-punctured. The monomials x^a y^b on the plane without the origin, and the missing quarter.

The program counts the missing places on the line a + b = -d and compares the count with d - 1.
"""

from mhb.figlib import WIDE, figure

LOW, HIGH = -4, 3
PLACES = [(a, b) for a in range(LOW, HIGH + 1) for b in range(LOW, HIGH + 1)]
MISSING = [(a, b) for a, b in PLACES if a < 0 and b < 0]
D = 4
for d in range(2, 9):
    assert sum(1 for a in range(-d, d + 1) if a < 0 and -d - a < 0) == d - 1

ALT = ("A lattice of dots with the axes a and b. The places with b at least 0 have one tint and the label x "
       "not zero. The places with a at least 0 and b below 0 have another tint, with the label y not zero. The dots with "
       "a and b both negative are larger and colored. A dashed line a + b = -4 goes through three of them.")


@figure("g14-cech-punctured", size=(WIDE, 2.9), alt=ALT)
def punctured(c):
    e = 0.45
    c.region([(LOW - e, -e), (HIGH + e, -e), (HIGH + e, HIGH + e), (LOW - e, HIGH + e)], color="series1", k=0.88)
    c.region([(-e, LOW - e), (HIGH + e, LOW - e), (HIGH + e, -e), (-e, -e)], color="series3", k=0.88)
    c.arrow((LOW - 0.6, 0), (HIGH + 1, 0), color="muted", width=0.6)
    c.arrow((0, LOW - 0.6), (0, HIGH + 1), color="muted", width=0.6)
    c.label((HIGH + 1, 0), "a", pos="right", color="muted")
    c.label((0, HIGH + 1), "b", pos="above", color="muted")
    c.segment((LOW - 0.6, 0.6), (-0.4, -D + 0.4), color="series2", width=0.8, dash="dashed")
    for p in PLACES:
        if p in MISSING:
            c.point(p, color="series2", r=2.6)
        else:
            c.point(p, color="ink", r=1.3)
    c.label((-1, -1), r"\frac{1}{xy}", pos="below left", color="series2", gap=3.0)
    c.label((HIGH + 0.6, 1.9), r"x \neq 0: \ b \geq 0", pos="right", color="series1")
    c.label((HIGH + 0.6, -2.0), r"y \neq 0: \ a \geq 0", pos="right", color="series3")
    c.label((LOW - 0.55, -2.0), r"a, b \leq -1", pos="left", color="series2")
    c.label((LOW - 0.6, 0.6), "a + b = -4", pos="left", color="series2", size="small")
