"""S18, Chapter 3, fig:rexp-cross (05-rexp-compare.md).

y = 2^x and y = 3^x on -2 <= x <= 1.7, crossing at (0, 1), with the values at x = 1.5 (3^1.5 > 2^1.5) and at
x = -1.5 (3^-1.5 < 2^-1.5).
"""
from mhb.figlib import FULL, figure

X = 1.5
assert 3 ** X > 2 ** X and 3 ** -X < 2 ** -X
assert 5.19 < 3 ** X < 5.2 and 2.82 < 2 ** X < 2.83 and 0.19 < 3 ** -X < 0.2 and 0.35 < 2 ** -X < 0.36


@figure("s18-rexp-cross", size=(FULL, 2.6), aspect="auto", alt="The curves y = 2 to the x and y = 3 to the x for x from -2 to 1.7. They cross at (0, 1). At x = 1.5, 3 to the x, about 5.2, is above 2 to the x, about 2.83. At x = -1.5, 3 to the x, about 0.19, is below 2 to the x, about 0.35.")
def cross(c):
    c.axes(-2.1, 1.9, 0, 5.8, xticks=[-1.5, -1, 1, 1.5], yticks=[2, 3, 4, 5])
    c.function(lambda x: 2 ** x, -2.1, 1.85, n=301, color="ink")
    c.function(lambda x: 3 ** x, -2.1, 1.58, n=301, color="accent")
    c.point((0, 1), color="ink", label="(0,\\ 1)", pos="below right")
    for x in (X, -X):
        c.segment((x, 0), (x, max(2 ** x, 3 ** x)), color="muted", dash="dotted")
        c.point((x, 2 ** x), color="ink")
        c.point((x, 3 ** x), color="accent")
    c.label((1.58, 3 ** 1.58), "3^x", pos="left", color="accent")
    c.label((1.85, 2 ** 1.85), "2^x", pos="right", color="ink")
