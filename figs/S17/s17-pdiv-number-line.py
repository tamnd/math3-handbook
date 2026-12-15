"""S17, Chapter 7, fig:pdiv-number-line (02-pdiv-theorem.md).

Division of 47 by 5 on the number line. Top: nine jumps of 5 reach 45, and the remainder 2 is less than 5.
Bottom: eight jumps reach 40 and leave 7, which is not less than 5, so one more jump fits.
"""
from mhb.figlib import FULL, figure

assert 47 == 5 * 9 + 2 and 0 <= 2 < 5 and 47 == 5 * 8 + 7 and 7 >= 5


def hop(c, a, b, y, color):
    pts = [(a + (b - a) * t / 20, y + 1.6 * (t / 20) * (1 - t / 20) * 4 * 0.5) for t in range(21)]
    c.path(pts, color=color, width=0.7, arrow="->")


@figure("s17-pdiv-number-line", size=(FULL, 1.5), aspect="auto", alt="Two number lines from 0 to 50. On the upper line, nine arcs of length 5 go from 0 to 45, and a short marked piece from 45 to 47 shows the remainder 2. On the lower line, eight arcs reach 40, and a longer piece from 40 to 47 shows 7, with room for one more jump of 5.")
def line(c):
    for y, n, col in ((2.6, 9, "accent"), (0.0, 8, "muted")):
        c.number_line(0, 50, step=5, y=y, every=1)
        for k in range(n):
            hop(c, 5 * k, 5 * k + 5, y, "ink")
        c.segment((5 * n, y), (47, y), color=col, width=3.0)
        c.point((47, y), color=col)
        c.label((47, y), "47", pos="above right", size="footnotesize", color=col)
    c.label((52, 2.6), "47 = 5 \\cdot 9 + 2,\\ 2 < 5", pos="right", size="footnotesize")
    c.label((52, 0.0), "47 = 5 \\cdot 8 + 7,\\ 7 \\ge 5", pos="right", size="footnotesize")
