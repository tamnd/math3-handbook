"""S15, Chapter 6, fig:zp-given-roots (05-zp-higher.md, prop:zp-given-roots).

The graphs of y = a(x - 1)(x - 4) for a = 1, 1/2 and -1. All three meet the x-axis at the same two points, 1 and 4:
the equations a(x - 1)(x - 4) = 0 have the same roots for each a other than 0. The program checks the roots.
"""

from mhb.figlib import HALF, figure

A = [(1, "ink", "solid", "a = 1"), (0.5, "ink", "dashed", "a = 1/2"), (-1, "muted", "solid", "a = -1")]
for a, *_ in A:
    assert a * (1 - 1) * (1 - 4) == 0 and a * (4 - 1) * (4 - 4) == 0


@figure("s15-zp-given-roots", size=(HALF, 2.6), aspect="auto", alt="Three parabolas through the same two points of the x-axis, 1 and 4. Two open upwards, one narrower than the other, and one opens downwards.")
def given_roots(c):
    c.axes(-0.5, 5.5, -4, 5, xticks=[1, 2, 3, 4, 5], yticks=[-2, 2, 4], grid=True, halo=True)
    for a, col, dash, name in A:
        c.function(lambda x, a=a: a * (x - 1) * (x - 4), -0.3, 5.3, ymax=4.8, color=col, dash=dash)
    c.label((5.15, 4.4), "a = 1", pos="right", size="footnotesize")
    c.label((5.3, 0.5 * 4.3 * 1.3), "a = 1/2", pos="right", size="footnotesize")
    c.label((2.5, 2.25), "a = -1", pos="above", size="footnotesize", color="muted")
    c.point((1, 0), color="accent")
    c.point((4, 0), color="accent")
