"""S15, Chapter 10, fig:mm-pen-graph (02-mm-fences.md).

The area A(x) = x(40 - 2x) of the pen for 0 < x < 20, with the highest point (10, 200) and the five widths of the
table in the chapter opening as dots.
"""
from mhb.figlib import WIDE, figure

A = lambda x: x * (40 - 2 * x)
TABLE = [5, 8, 10, 12, 15]
assert [A(x) for x in TABLE] == [150, 192, 200, 192, 150]


@figure("s15-mm-pen-graph", size=(WIDE, 2.5), aspect="auto", alt="A downward arch from (0, 0) to (20, 0) with its top at (10, 200). Five dots on the arch at the widths 5, 8, 10, 12 and 15.")
def pen(c):
    c.axes(-1, 22, -15, 235, xlabel="x", ylabel="A", xticks=[5, 10, 15, 20], yticks=[50, 100, 150, 200], grid=True)
    c.function(A, 0, 20, color="ink")
    c.segment((10, 0), (10, 200), color="muted", dash="dashed")
    for x in TABLE:
        c.point((x, A(x)), color="accent")
    c.label((10, 200), "(10, 200)", pos="above right", size="footnotesize")
    c.label((16.5, 140), "A = x(40 - 2x)", pos="right", size="footnotesize")
