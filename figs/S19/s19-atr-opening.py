"""S19, Chapter 11, fig:atr-opening (index.md).

y = sin x on [-2 pi, 2 pi] and the line y = 1/2. The solutions in this range are
pi/6 - 2 pi, 5 pi/6 - 2 pi, pi/6, 5 pi/6; only pi/6 lies in [-pi/2, pi/2].
"""
import math

from mhb.figlib import FULL, figure

P = math.pi
sols = [P / 6 - 2 * P, 5 * P / 6 - 2 * P, P / 6, 5 * P / 6]
assert all(abs(math.sin(x) - 0.5) < 1e-12 for x in sols)
assert [x for x in sols if -P / 2 <= x <= P / 2] == [P / 6]


@figure("s19-atr-opening", size=(FULL, 2.0), aspect="auto", alt="The sine wave from -2 pi to 2 pi, with the part from -pi/2 to pi/2 drawn in colour. The dashed line y = 1/2 meets the wave at four points. Only one of them, at x = pi/6, lies on the coloured part.")
def opening(c):
    c.axes(-2 * P - 0.3, 2 * P + 0.4, -1.3, 1.4,
           xticks=[-2 * P, -P, -P / 2, P / 2, P, 2 * P],
           xticklabels=["-2\\pi", "-\\pi", "-\\tfrac{\\pi}{2}", "\\tfrac{\\pi}{2}", "\\pi", "2\\pi"], yticks=[-1, 1],
           halo=True)
    c.function(math.sin, -2 * P, 2 * P, color="muted")
    c.function(math.sin, -P / 2, P / 2, color="accent")
    c.segment((-2 * P, 0.5), (2 * P, 0.5), dash="dashed", color="muted")
    c.label((2 * P, 0.5), "y = \\tfrac12", pos="above", size="footnotesize")
    for x in sols:
        if x == P / 6:
            c.point((x, 0.5), "\\tfrac{\\pi}{6}", pos="above left", color="accent", size="footnotesize")
        else:
            c.point((x, 0.5), color="muted")
