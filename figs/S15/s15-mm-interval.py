"""S15, Chapter 10, fig:mm-interval (05-mm-interval.md).

Three panels of y = x^2 - 4x + 1 (dashed) with the part over an interval drawn solid: [0, 5] with the vertex inside,
[3, 5] with the vertex to the left, [-2, 1] with the vertex to the right. The lowest point on each interval is marked.
"""
from mhb.figlib import FULL, figure

f = lambda x: x * x - 4 * x + 1
CASES = [(0, 5, 2), (3, 5, 3), (-2, 1, 1)]
assert f(2) == -3 and f(3) == f(1) == -2 and f(5) == 6 and f(-2) == 13


@figure("s15-mm-interval", size=(FULL, 2.0), panels=3, share=True, aspect="auto", alt="Three panels with the same dashed upward parabola. In each, a solid piece over an interval and its lowest point. In the first the lowest point is the vertex; in the second it is the left end of the piece; in the third it is the right end.")
def interval(a, b, d):
    for panel, (p, q, low) in zip((a, b, d), CASES):
        panel.axes(-2.5, 5.5, -4, 14, xticks=[-2, 2, 4], yticks=[-3, 5, 10], grid=True)
        panel.function(f, -2.3, 5.3, color="muted", dash="dashed")
        panel.function(f, p, q, color="ink", width=1.3)
        panel.point((p, f(p)), color="ink")
        panel.point((q, f(q)), color="ink")
        panel.point((low, f(low)), color="accent")
        panel.caption = rf"${p} \le x \le {q}$"
