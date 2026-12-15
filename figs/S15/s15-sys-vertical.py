"""S15, Chapter 12, fig:sys-vertical (03-sys-tangent.md).

Two panels with y = x^2. (a) The vertical line x = 1 meets the parabola only at (1, 1) and crosses it. (b) The
tangent y = 2x - 1 meets it only at (1, 1), and the parabola stays above it.
"""
from mhb.figlib import FULL, figure

assert all((x * x - (2 * x - 1)) == (x - 1) ** 2 for x in range(-5, 6))


@figure("s15-sys-vertical", size=(FULL, 2.2), panels=2, share=True, aspect="auto", alt="Two panels with the same upward parabola through the origin. In the first, a vertical line through x = 1 crosses the parabola at (1, 1). In the second, a rising line touches the parabola at (1, 1), and the parabola stays above the line.")
def vertical(a, b):
    for p in (a, b):
        p.axes(-2.5, 2.5, -2, 5, xticks=[-2, -1, 1, 2], yticks=[2, 4], grid=True)
        p.function(lambda x: x * x, -2.2, 2.2, color="ink")
        p.point((1, 1), "(1, 1)", pos="left" if p is b else "right", color="accent")
    a.segment((1, -2), (1, 5), color="accent")
    a.label((1, 4.6), "x = 1", pos="right", size="footnotesize", color="accent")
    a.caption = "a vertical line"
    b.function(lambda x: 2 * x - 1, -0.5, 2.5, color="accent")
    b.label((2.5, 4), "y = 2x - 1", pos="below right", size="footnotesize", color="accent")
    b.caption = "the tangent at (1, 1)"
