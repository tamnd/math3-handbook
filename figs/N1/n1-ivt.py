"""N1, Chapter 6, fig:int-ivt. A continuous graph that starts below a level line and ends above it.

The function f(x) = 1.5 + 0.6 (x - 0.5)(x - 1.5)(x - 2.5) on [0, 3] has f(0) = 0.375 and f(3) = 2.625. The level
y = 1.5 lies between them, and the graph crosses it at the three points 0.5, 1.5 and 2.5. The intermediate value
theorem promises at least one crossing; it does not say how many. The program checks the end values and the three
crossings.
"""

from mhb.figlib import WIDE, figure, style

Y = 1.5
ROOTS = (0.5, 1.5, 2.5)


def f(x):
    return Y + 0.6 * (x - 0.5) * (x - 1.5) * (x - 2.5)


assert abs(f(0) - 0.375) < 1e-12 and abs(f(3) - 2.625) < 1e-12
assert all(abs(f(r) - Y) < 1e-12 for r in ROOTS)
assert f(0) < Y < f(3)


@figure("n1-ivt", size=(WIDE, 2.2), aspect="auto", alt="A wavy rising curve from a low point over a to a high point over b; a horizontal dashed line at height y between the two end values meets the curve at three points.")
def ivt(c):
    c.axes(0, 3.3, 0, 3, xlabel="x", ylabel="", xticks=[0, 3], xticklabels=[r"$a$", r"$b$"], yticks=[f(0), Y, f(3)], yticklabels=[r"$f(a)$", r"$y$", r"$f(b)$"])
    c.segment((0, Y), (3.2, Y), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((3, 0), (3, f(3)), color="muted", width=style.CONSTR, dash="dashed")
    c.function(f, 0, 3, color="accent")
    c.point((0, f(0)), color="accent", r=1.5)
    c.point((3, f(3)), color="accent", r=1.5)
    for r in ROOTS:
        c.segment((r, 0), (r, Y), color="muted", width=style.CONSTR, dash="dotted")
        c.point((r, Y), r=1.5)
    c.label((ROOTS[0], 0), r"c_1", pos="below", size="footnotesize")
    c.label((ROOTS[1], 0), r"c_2", pos="below", size="footnotesize")
    c.label((ROOTS[2], 0), r"c_3", pos="below", size="footnotesize")
