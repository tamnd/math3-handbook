"""T8, Chapter 6, fig:dbak-powers. The powers of 2 and of 3 on a logarithmic line.

The program finds the pairs a, b >= 1 whose distance on the line is smaller than for all earlier pairs, and checks that they
are (2, 1), (3, 2), (8, 5), (19, 12) in this range.
"""

from math import log

from mhb.figlib import figure

L2, L3 = log(2), log(3)
END = 13.9
best, RECORD = 9.0, []
for b in range(1, 13):
    a = round(b * L3 / L2)
    d = abs(a * L2 - b * L3)
    if d < best:
        best = d
        RECORD.append((a, b))
assert RECORD == [(2, 1), (3, 2), (8, 5), (19, 12)]

ALT = ("A horizontal line with marks above it for the powers of 2 up to 2^20 and marks below it for the powers of 3 up to 3^12. "
       "The marks of 2^8 and 3^5 almost meet, and those of 2^19 and 3^12 lie nearer still. Both pairs are drawn thicker.")


@figure("t8-dbak-powers", size=(5.2, 1.15), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.35, 14.3, -1.05, 1.05)
    c.segment((-0.2, 0), (14.2, 0), color="ink", width=0.7)
    near = {8: 5, 19: 12}
    for a in range(0, 21):
        hot = a in near
        c.segment((a * L2, 0), (a * L2, 0.42), color="ink" if hot else "series1", width=1.6 if hot else 0.8)
        if a in (0, 1, 2, 3, 5, 8, 11, 14, 16, 19):
            c.label((a * L2, 0.45), f"2^{{{a}}}", pos="above", size="footnotesize", color="ink" if hot else "series1")
    for b in range(0, 13):
        hot = b in near.values()
        c.segment((b * L3, 0), (b * L3, -0.42), color="ink" if hot else "series2", width=1.6 if hot else 0.8)
        c.label((b * L3, -0.45), f"3^{{{b}}}", pos="below", size="footnotesize", color="ink" if hot else "series2")
