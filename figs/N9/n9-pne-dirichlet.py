"""N9, Chapter 8, fig:pne-dirichlet. The Dirichlet integral of the trial functions r^p cos(2 theta) on the unit disc.

(a) The profiles r^p for p = 1.2, 2 and 5. (b) D(v)/pi = (p + 4/p)/2 against p. The program checks the formula with a
midpoint sum of (v_r^2 + v_theta^2/r^2) r, checks the three values 2.267, 2 and 2.9, and checks that p = 2 is the least
one.
"""

from mhb.figlib import FULL, figure

POWERS = (1.2, 2, 5)
COLORS = ("series1", "ink", "series2")


def dirichlet(p):
    return (p + 4 / p) / 2


for p, value in zip(POWERS, (2.267, 2, 2.9)):
    m = 20000
    total = sum((p * p + 4) * ((j + 0.5) / m) ** (2 * p - 1) for j in range(m)) / m
    assert abs(total - dirichlet(p)) < 1e-6
    assert abs(dirichlet(p) - value) < 5e-4
assert min(dirichlet(0.5 + j / 100) for j in range(600)) == dirichlet(2)

ALT = ("Two panels. Left: three curves from (0, 0) to (1, 1); the curve for p = 1.2 is almost straight, the curve for "
       "p = 2 is a parabola, and the curve for p = 5 stays low and rises at the end. Right: a curve that falls to its "
       "least value 2 at p = 2 and rises slowly after it, with dots at p = 1.2, 2 and 5.")


@figure("n9-pne-dirichlet", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def dirichlet_integral(left, right):
    left.axes(0, 1, 0, 1, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    for p, col, at, pos in zip(POWERS, COLORS, (0.42, 0.62, 0.8), ("above left", "below right", "below right")):
        left.function(lambda r, p=p: r ** p, 0, 1, n=200, color=col, width=1.2)
        left.label((at, at ** p), f"p = {p}", pos=pos, size="footnotesize", color=col, gap=2)
    left.caption = "the profile $r^p$"
    right.axes(0, 6, 0, 4, xlabel="p", ylabel="", xticks=[2, 4, 6], yticks=[1, 2, 3, 4], over=0.25)
    right.helper((0, 2), (2, 2))
    right.helper((2, 0), (2, 2))
    right.function(dirichlet, 0.55, 6, n=300, color="muted", width=1.0)
    for p, col in zip(POWERS, COLORS):
        right.point((p, dirichlet(p)), color=col, r=2)
    right.caption = r"$D(v)/\pi$"
