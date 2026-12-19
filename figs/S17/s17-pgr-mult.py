"""S17, Chapter 10, fig:pgr-mult (02-pgr-multiplicity.md).

y = (x + 1)(x - 1)^k for k = 1, 2, 3, near the root 1.
"""
from mhb.figlib import FULL, figure


def side_ticks(c, f, xs, d=0.1, names=None, near=float("inf")):
    """The tick labels of x on the side of the x-axis away from the graph of f near each tick: below where the
    graph is above the axis on both sides or more than `near` below it, above where it is just below, and on the
    side where it is above at a root."""
    for i, x in enumerate(xs):
        left, right = f(x - d) > 0, f(x + d) > 0
        if left == right:
            pos = "below" if left or abs(f(x)) > near else "above"
        else:
            pos = "below left" if left else "below right"
        c.label((x, 0), names[i] if names else f"{x:g}", pos=pos, size="footnotesize", gap=2.6)

g = lambda k: (lambda x: (x + 1) * (x - 1) ** k)
assert g(2)(0.9) > 0 and g(2)(1.1) > 0 and g(3)(0.9) < 0 < g(3)(1.1)


@figure("s17-pgr-mult", size=(FULL, 2.3), panels=3, share=False, aspect="auto", alt="Three graphs, each crossing the x-axis at -1. Left: the graph crosses the axis at 1 at an angle. Middle: the graph comes down to the axis at 1, touches it and goes back up. Right: the graph crosses the axis at 1 and is flat there.")
def mult(a, b, c):
    for p, k in zip((a, b, c), (1, 2, 3)):
        # the graph crosses or touches the x-axis at both ticks: their labels go on the side where it is above
        p.axes(-1.6, 2.2, -2, 2.4, xticks=[-1, 1], yticks=[1], xticklabels=["", ""], yticklabels=[""])
        side_ticks(p, g(k), [-1, 1])
        # in (b) the graph passes through (0, 1), on the y-axis: the label 1 there gets a halo
        p.label((0, 1), "1", pos="left", size="footnotesize", gap=2.6, halo=k == 2)
        p.function(g(k), -1.5, 2.1, n=300, ymax=2.4, color="accent")
        p.point((1, 0), color="accent")
        p.caption = f"$k = {k}$"
