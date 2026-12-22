"""N9, Chapter 9, fig:phj-envelope. The lines u = ax - a^2/4 and their envelope u = x^2.

The program checks that each line solves u = x u' - u'^2/4, touches the parabola at x = a/2, and lies below it.
"""

from mhb.figlib import FULL, figure

X0, X1, U0, U1 = -2.0, 2.0, -1.5, 4.0
AS = [k / 2 for k in range(-6, 7)]


def line(a, x):
    return a * x - a * a / 4


for a in AS:
    assert abs(line(a, a / 2) - (a / 2) ** 2) < 1e-12
    for x in (-1.7, -0.3, 0.9):
        assert abs(line(a, x) - (x * a - a * a / 4)) < 1e-12 and x * x - line(a, x) >= 0
        assert abs(x * x - line(a, x) - (x - a / 2) ** 2) < 1e-12


def clip(a):
    if a == 0:
        return (X0, 0), (X1, 0)
    xs = sorted(((U0 + a * a / 4) / a, (U1 + a * a / 4) / a))
    lo, hi = max(X0, xs[0]), min(X1, xs[1])
    return (lo, line(a, lo)), (hi, line(a, hi))


ALT = ("A thick parabola that opens upward, and thirteen thin straight lines. Each line touches the parabola at one "
       "point and lies below it elsewhere. No line enters the region above the parabola.")


@figure("n9-phj-envelope", size=(FULL * 0.7, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(X0, X1, U0, U1, xlabel="x", ylabel="u", xticks=[-1, 1], yticks=[], over=0.2, bare="0")
    for a in AS:
        c.segment(*clip(a), color="muted", width=0.6)
    c.function(lambda x: x * x, X0, X1, n=200, color="accent", width=1.6)
