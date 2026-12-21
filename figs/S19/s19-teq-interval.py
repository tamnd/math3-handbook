"""S19, Chapter 12, fig:teq-interval (02-teq-interval.md).

y = sin 2x on [0, 2 pi] and the line y = sqrt(3)/2. They meet at x = pi/6, pi/3, 7 pi/6 and 4 pi/3.
"""
import math

from mhb.figlib import FULL, figure

P = math.pi
H = math.sqrt(3) / 2
SOLS = [P / 6, P / 3, 7 * P / 6, 4 * P / 3]
assert all(abs(math.sin(2 * x) - H) < 1e-12 for x in SOLS)
grid = [(i + 0.37) * 2 * P / 20000 for i in range(20000)]
crossings = sum(1 for u, v in zip(grid, grid[1:]) if (math.sin(2 * u) - H) * (math.sin(2 * v) - H) < 0)
assert crossings == 4


@figure("s19-teq-interval", size=(FULL, 2.0), aspect="auto", alt="The graph of y = sin 2x from 0 to 2 pi, two full waves. A dashed horizontal line at the height square root of 3 over 2 meets each wave twice near its top, at x = pi/6, pi/3, 7 pi/6 and 4 pi/3, marked with dots.")
def interval(a):
    a.axes(-0.3, 2 * P + 0.4, -1.3, 1.5, xticks=[P / 2, P, 3 * P / 2, 2 * P],
           xticklabels=["\\tfrac{\\pi}{2}", "\\pi", "\\tfrac{3\\pi}{2}", "2\\pi"], yticks=[-1, 1], halo=True)
    a.function(lambda x: math.sin(2 * x), 0, 2 * P, n=400, color="muted")
    a.segment((0, H), (2 * P, H), dash="dashed", color="muted")
    a.label((2 * P, H), "y = \\tfrac{\\sqrt3}{2}", pos="above left", size="footnotesize")
    for x in SOLS:
        a.point((x, H), color="accent")
