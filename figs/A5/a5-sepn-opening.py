"""A5, Chapter 4, fig:sepn-opening. The cubic x^3 - 3x + 2 and its derivative.

f = x^3 - 3x + 2 = (x - 1)^2 (x + 2) crosses the axis at -2 and touches it at the double root 1. Its derivative
f' = 3x^2 - 3 vanishes at -1 and at 1, so 1 is a root of f and of f'. The program checks the factorization and the
roots. Both graphs are drawn at reduced height (f/2 and f'/3); the y ticks carry the true values.
"""

from mhb.figlib import figure


def f(x):
    return x ** 3 - 3 * x + 2


def df(x):
    return 3 * x ** 2 - 3


for x in (-2.5, -1.0, 0.0, 0.5, 1.7, 3.0):
    assert abs(f(x) - (x - 1) ** 2 * (x + 2)) < 1e-12
    assert abs((f(x + 1e-6) - f(x - 1e-6)) / 2e-6 - df(x)) < 1e-5
assert f(1) == 0 and f(-2) == 0 and df(1) == 0 and df(-1) == 0 and df(-2) != 0

ALT = ("Two graphs side by side. Left: the cubic f of x equal to x cubed minus 3x plus 2, which crosses the x axis "
       "at minus 2 and touches it at 1. Right: its derivative 3x squared minus 3, a parabola with zeros at minus 1 "
       "and 1. A dashed vertical line at x equal to 1 runs through both panels.")


@figure("a5-sepn-opening", size=(5.3, 2.3), panels=2, share=False, alt=ALT)
def opening(a, b):
    a.axes(-2.5, 2.2, -2.4, 2.6, xlabel="x", ylabel="", xticks=(), yticks=(-2, 2), yticklabels=("-4", "4"))
    a.helper((1, -2.2), (1, 2.5))
    a.function(lambda x: f(x) / 2, -2.45, 2.1, ymax=2.6)
    a.point((-2, 0), "-2", pos="below right", color="accent", r=2.2, lcolor="ink", size="footnotesize")
    a.point((1, 0), "1", pos="below right", color="accent", r=2.2, lcolor="ink", size="footnotesize")
    a.label((1.95, 2.1), "f", pos="left")

    b.axes(-2.0, 2.0, -1.4, 2.6, xlabel="x", ylabel="", xticks=(), yticks=(2,), yticklabels=("6",))
    b.helper((1, -1.3), (1, 2.5))
    b.function(lambda x: df(x) / 3, -1.9, 1.9, ymax=2.6)
    b.point((-1, 0), "-1", pos="below left", color="accent", r=2.2, lcolor="ink", size="footnotesize")
    b.point((1, 0), "1", pos="below right", color="accent", r=2.2, lcolor="ink", size="footnotesize")
    b.label((1.85, 2.4), "f'", pos="left")
