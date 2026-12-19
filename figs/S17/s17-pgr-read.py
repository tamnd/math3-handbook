"""S17, Chapter 10, fig:pgr-read (05-pgr-from-graph.md).

(a) (x + 2)(x - 1)(x - 3) through (0, 6). (b) (1/2)(x + 1)^2 (x - 2)(x - 4) through (0, 4).
"""
from mhb.figlib import FULL, figure


def root_ticks(c, f, xs):
    """The tick labels of x on the side of each tick where the graph of f is above the x-axis."""
    for x in xs:
        left, right = f(x - 0.1) > 0, f(x + 0.1) > 0
        pos = "below" if left == right else ("below left" if left else "below right")
        c.label((x, 0), f"{x}", pos=pos, size="footnotesize", gap=2.6)

p = lambda x: (x + 2) * (x - 1) * (x - 3)
q = lambda x: 0.5 * (x + 1) ** 2 * (x - 2) * (x - 4)
assert p(0) == 6 and q(0) == 4
for x in range(-3, 6):
    assert p(x) == x ** 3 - 2 * x ** 2 - 5 * x + 6


@figure("s17-pgr-read", size=(FULL, 2.9), panels=2, share=False, aspect="auto", alt="Left: a cubic that crosses the x-axis at -2, 1 and 3 and passes through (0, 6). Right: a quartic that touches the x-axis at -1, passes through (0, 4), and crosses the axis at 2 and at 4.")
def read(a, b):
    a.axes(-2.8, 3.8, -10, 10, xticks=[-2, -1, 1, 2, 3], yticks=[-5, 5], xticklabels=[""] * 5)
    root_ticks(a, p, [-2, -1, 1, 2, 3])
    a.function(p, -2.7, 3.7, n=300, ymax=10, color="accent")
    for r in (-2, 1, 3):
        a.point((r, 0), color="accent")
    a.point((0, 6), "(0, 6)", pos="above right", size="footnotesize")
    a.caption = "a cubic"
    b.axes(-2, 4.6, -10, 10, xticks=[-1, 1, 2, 3, 4], yticks=[-5, 5], xticklabels=[""] * 5)
    root_ticks(b, q, [-1, 1, 2, 3, 4])
    b.function(q, -1.9, 4.5, n=300, ymax=10, color="accent")
    for r in (-1, 2, 4):
        b.point((r, 0), color="accent")
    b.point((0, 4), "(0, 4)", pos="below right", size="footnotesize")
    b.caption = "a quartic"
