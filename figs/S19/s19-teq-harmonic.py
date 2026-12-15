"""S19, Chapter 12, fig:teq-harmonic (04-teq-harmonic.md).

y = sin x + sqrt(3) cos x = 2 sin(x + pi/3) on [0, 2 pi] and the line y = 1. They meet at x = pi/2 and 11 pi/6.
"""
import math

from mhb.figlib import FULL, figure

P = math.pi
S3 = math.sqrt(3)


def f(x):
    return math.sin(x) + S3 * math.cos(x)


assert all(abs(f(x) - 2 * math.sin(x + P / 3)) < 1e-12 for x in [0.1 * i for i in range(63)])
SOLS = [P / 2, 11 * P / 6]
assert all(abs(f(x) - 1) < 1e-12 for x in SOLS)
grid = [(i + 0.37) * 2 * P / 20000 for i in range(20000)]
assert sum(1 for u, v in zip(grid, grid[1:]) if (f(u) - 1) * (f(v) - 1) < 0) == 2


@figure("s19-teq-harmonic", size=(FULL, 2.2), aspect="auto", alt="The graph of y = sin x + square root of 3 cos x from 0 to 2 pi, one wave of height 2 with its top at x = pi/6. A dashed horizontal line y = 1 meets the wave at x = pi/2 and x = 11 pi/6, marked with dots.")
def harmonic(a):
    a.axes(-0.3, 2 * P + 0.4, -2.3, 2.5, xticks=[P / 2, P, 3 * P / 2, 2 * P],
           xticklabels=["\\tfrac{\\pi}{2}", "\\pi", "\\tfrac{3\\pi}{2}", "2\\pi"], yticks=[-2, 1, 2])
    a.function(f, 0, 2 * P, n=400, color="muted")
    a.segment((0, 1), (2 * P, 1), dash="dashed", color="muted")
    a.label((P, 1), "y = 1", pos="above", size="footnotesize")
    a.point((P / 2, 1), "\\tfrac{\\pi}{2}", pos="above right", color="accent", size="footnotesize")
    a.point((11 * P / 6, 1), "\\tfrac{11\\pi}{6}", pos="above left", color="accent", size="footnotesize")
    a.label((0.1, -1.5), "y = 2\\sin\\left(x + \\tfrac{\\pi}{3}\\right)", pos="right", color="muted", size="footnotesize")
