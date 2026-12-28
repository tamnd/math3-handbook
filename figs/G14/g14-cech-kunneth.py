"""G14, Chapter 2, fig:cech-kunneth. The dimensions h^n(O(a, b)) on the product of two lines.

The numbers come from the Künneth formula and the numbers of the line. The program checks that at most one h^n is not
zero, that its value is |a + 1| |b + 1|, and that h^0 - h^1 + h^2 = (a + 1)(b + 1).
"""

from mhb.figlib import WIDE, figure

LOW, HIGH = -5, 4


def line(m):
    return (max(m + 1, 0), max(-m - 1, 0))


def quadric(a, b):
    p, q = line(a), line(b)
    return (p[0] * q[0], p[0] * q[1] + p[1] * q[0], p[1] * q[1])


TABLE = {(a, b): quadric(a, b) for a in range(LOW, HIGH + 1) for b in range(LOW, HIGH + 1)}
for (a, b), h in TABLE.items():
    assert sum(1 for x in h if x) <= 1 and sum(h) == abs(a + 1) * abs(b + 1)
    assert h[0] - h[1] + h[2] == (a + 1) * (b + 1)
assert TABLE[(-2, 3)] == (0, 4, 0)

ALT = ("A square table with a from -5 to 4 to the right and b from -5 to 4 upward. The column a = -1 and the row b = -1 "
       "contain only zeros. The part to the upper right has the label h^0, the part to the lower left the label h^2, "
       "and the other two parts the label h^1. The numbers grow away from the two lines.")
COLOR = ("series1", "series2", "series3")


@figure("g14-cech-kunneth", size=(WIDE, 3.0), alt=ALT)
def kunneth(c):
    e = 0.5
    parts = (((0, 0), (HIGH, HIGH), 0), ((LOW, 0), (-2, HIGH), 1), ((0, LOW), (HIGH, -2), 1), ((LOW, LOW), (-2, -2), 2))
    for (a0, b0), (a1, b1), n in parts:
        c.region([(a0 - e, b0 - e), (a1 + e, b0 - e), (a1 + e, b1 + e), (a0 - e, b1 + e)], color=COLOR[n], k=0.86)
    for (a, b), h in TABLE.items():
        n = next((k for k in range(3) if h[k]), None)
        c.label((a, b), str(sum(h)), pos="center", size="footnotesize", color="muted" if n is None else "ink")
    for m in range(LOW, HIGH + 1):
        c.label((m, LOW - e), str(m), pos="below", size="footnotesize", color="muted")
        c.label((LOW - e, m), str(m), pos="left", size="footnotesize", color="muted")
    c.label((HIGH + 0.75, LOW - e), "a", pos="below right", color="muted")
    c.label((LOW - e, HIGH + 0.75), "b", pos="above left", color="muted")
    c.label((HIGH + e, 2), "h^0", pos="right", color=COLOR[0])
    c.label((HIGH + e, -3.5), "h^1", pos="right", color=COLOR[1])
    c.label((LOW - 1.25, 2), "h^1", pos="left", color=COLOR[1])
    c.label((LOW - 1.25, -3.5), "h^2", pos="left", color=COLOR[2])
