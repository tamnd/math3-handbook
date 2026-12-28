"""G14, Chapter 3, fig:cpsp-exponents. The exponents (a_0, a_1) for the projective line and the lines of degree m.

The program counts the points of the two lines in the regions: 3 for m = 2 and 3 for m = -4.
"""

from mhb.figlib import figure

LOW, HIGH = -5, 4
LINES = (2, -4)


def on(m):
    return [(a, m - a) for a in range(LOW, HIGH + 1) if LOW <= m - a <= HIGH]


assert sum(1 for a, b in on(2) if a >= 0 and b >= 0) == 3
assert sum(1 for a, b in on(-4) if a < 0 and b < 0) == 3

ALT = ("A square grid of points. The upper right quarter with both exponents at least 0 is tinted and marked N empty. "
       "The lower left quarter with both exponents negative is tinted in a second color and marked N = {0, 1}. The "
       "other quarters are marked N = {0} and N = {1}. The line for m = 2 has three points in the first quarter, the "
       "line for m = -4 has three points in the second.")


@figure("g14-cpsp-exponents", size=(4.6, 3.4), alt=ALT)
def exponents(c):
    lo, hi, cut = LOW - 0.5, HIGH + 0.5, -0.5
    c.region([(cut, cut), (hi, cut), (hi, hi), (cut, hi)], color="series1", k=0.84)
    c.region([(lo, lo), (cut, lo), (cut, cut), (lo, cut)], color="series2", k=0.84)
    for a in range(LOW, HIGH + 1):
        for b in range(LOW, HIGH + 1):
            if a + b not in LINES:
                c.point((a, b), color="muted", r=0.8)
    for m in LINES:
        pts = on(m)
        c.segment(pts[0], pts[-1], color="ink", width=0.8)
        for a, b in pts:
            c.point((a, b), color="ink", r=2.3, hollow=(a < 0) != (b < 0))
    c.label((hi + 0.1, -1.7), "m = 2", pos="right", size="small")
    c.label((hi + 0.1, -4.9), "m = -4", pos="right", size="small", color="ink")
    c.label((hi + 0.1, 3), r"N = \varnothing", pos="right", size="small", color="series1")
    c.label((lo - 0.1, -4), r"N = \{0, 1\}", pos="left", size="small", color="series2")
    c.label((lo - 0.1, 3), r"N = \{0\}", pos="left", size="small", color="muted")
    c.label((hi + 0.1, -3.3), r"N = \{1\}", pos="right", size="small", color="muted")
    c.label((0, lo - 0.1), "0", pos="below", size="footnotesize", color="muted")
    c.label((hi - 0.5, lo - 0.1), "a_0", pos="below", size="small")
    c.label((lo - 0.1, 0), "0", pos="left", size="footnotesize", color="muted")
    c.label((lo - 0.1, hi - 0.3), "a_1", pos="left", size="small")
