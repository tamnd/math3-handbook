"""S17, Chapter 8, fig:rft-opening (index.md).

y = p(x) = x^3 - 4x^2 + x + 6 = (x + 1)(x - 2)(x - 3). The remainder of p on division by x - a is the height p(a):
6 at a = 0, 4 at a = 1, 10 at a = 4, and 0 at the roots -1, 2, 3, where x - a is a factor.
"""
from mhb.figlib import WIDE, figure

p = lambda x: x**3 - 4 * x**2 + x + 6
for x in range(-4, 8):
    assert p(x) == (x + 1) * (x - 2) * (x - 3)
assert (p(0), p(1), p(4)) == (6, 4, 10)
# p = (x - 4)(x^2 + 1) + 10: the remainder by x - 4 is 10
for x in range(-4, 8):
    assert p(x) == (x - 4) * (x * x + 1) + 10


@figure("s17-rft-opening", size=(WIDE, 3.0), aspect="auto", alt="The graph of a cubic that crosses the x-axis at minus 1, 2 and 3. Dashed vertical segments go up from the x-axis to the graph at x equals 0, 1 and 4, with the heights 6, 4 and 10 written next to them. The three crossing points are marked as remainder 0.")
def opening(c):
    c.axes(-1.8, 4.8, -5, 12, xticks=[-1, 1, 2, 3, 4], yticks=[-4, 4, 8], grid=True, xticklabels=["", "1", "2", "3", "4"])
    c.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=2.6)
    c.function(p, -1.45, 4.45, color="series1", ymax=12)
    for a, pos in ((0, "right"), (1, "right"), (4, "left")):
        c.segment((a, 0), (a, p(a)), color="muted", dash="dashed", width=0.6)
        c.point((a, p(a)), color="series1", r=2.0)
        c.label((a, p(a) / 2), str(p(a)), pos=pos, size="footnotesize")
    for r in (-1, 2, 3):
        c.point((r, 0), color="ink", r=2.0)
    c.label((2.5, -1.2), "\\text{remainder } 0", pos="below", size="footnotesize")
    c.label((4.0, 10), "p(4) = 10", pos="left", size="footnotesize", color="series1")
