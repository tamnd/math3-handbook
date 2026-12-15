"""S17, Chapter 10, fig:pgr-ends (01-pgr-ends.md).

Four end behaviours: x^4 - 2x^2, -(x^4 - 2x^2), x^3 - 2x, -(x^3 - 2x).
"""
from mhb.figlib import FULL, figure

shapes = [
    (lambda x: x ** 4 - 2 * x ** 2, "even degree, $a_n > 0$"),
    (lambda x: -(x ** 4 - 2 * x ** 2), "even degree, $a_n < 0$"),
    (lambda x: x ** 3 - 2 * x, "odd degree, $a_n > 0$"),
    (lambda x: -(x ** 3 - 2 * x), "odd degree, $a_n < 0$"),
]
f = shapes[0][0]
assert f(2) > 0 and f(-2) > 0 and shapes[2][0](2) > 0 > shapes[2][0](-2)


@figure("s17-pgr-ends", size=(FULL, 1.9), panels=4, share=False, aspect="auto", alt="Four small graphs. The first goes up at both ends, the second goes down at both ends, the third comes up from the bottom left and leaves at the top right, and the fourth comes down from the top left and leaves at the bottom right.")
def ends(a, b, c, d):
    for p, (g, cap) in zip((a, b, c, d), shapes):
        p.axes(-2.2, 2.2, -3, 3, xticks=(), yticks=(), zero="")
        p.function(g, -2.1, 2.1, n=300, ymax=3, color="accent")
        p.caption = cap
