"""S20, Chapter 2, fig:ari-line (03-ari-graphs.md).

The points (n, a_n) of the sequence 8, 11, 14, ... with a_n = 3n + 5, for n = 1 to 6. They lie on the line
y = 3x + 5 (dashed), which has slope 3 = d and meets the y-axis at 5 = a_1 - d. A slope triangle with run 1 and
rise 3 sits between the second and third points.
"""
from mhb.figlib import FULL, figure

pts = [(n, 3 * n + 5) for n in range(1, 7)]
assert [p[1] for p in pts] == [8, 11, 14, 17, 20, 23]
assert all(b[1] - a[1] == 3 for a, b in zip(pts, pts[1:]))


@figure("s20-ari-line", size=(FULL * 0.72, 2.4), aspect="auto", alt="Axes with n from 0 to 7 and values from 0 to 26. Dots at (1, 8), (2, 11), (3, 14), (4, 17), (5, 20) and (6, 23). A dashed line through them starts at (0, 5) on the vertical axis. A small right triangle under the line from (2, 11) to (3, 11) to (3, 14) is marked 1 and 3.")
def line(c):
    c.axes(0, 6.8, 0, 25, xlabel="n", ylabel="a_n", xticks=[1, 2, 3, 4, 5, 6], yticks=[5, 10, 15, 20, 25])
    c.function(lambda x: 3 * x + 5, 0, 6.6, color="muted", dash="dashed", width=0.8)
    c.point((0, 5), color="muted", hollow=True, r=2.2)
    c.path([(2, 11), (3, 11), (3, 14)], color="ink")
    c.label((2.5, 11), "1", pos="below", size="footnotesize", color="ink")
    c.label((3, 12.5), "3", pos="right", size="footnotesize", color="ink")
    for p in pts:
        c.point(p, color="accent", r=2.4)
    c.label((5.6, 3 * 5.6 + 5), "y = 3x + 5", pos="above left", size="footnotesize", color="muted")
