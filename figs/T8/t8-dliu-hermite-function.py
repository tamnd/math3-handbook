"""T8, Chapter 3, fig:dliu-hermite-function. The polynomial f(x) = x^2 (x-1)^3 (x-2)^3, with the area under it on [0, 1].

The program checks that f is positive on (0, 1), negative on (1, 2), and at most 0.16 in absolute value on [0, 2].
"""

from mhb.figlib import WIDE, figure


def f(x):
    return x**2 * (x - 1) ** 3 * (x - 2) ** 3


for i in range(1, 1000):
    assert f(i / 1000) > 0 > f(1 + i / 1000)
assert max(abs(f(i / 1000)) for i in range(2001)) < 0.16

ALT = ("The graph of a polynomial with zeros at 0, 1 and 2. It touches the axis at 0, has a hill between 0 and 1, whose area is "
       "shaded, crosses the axis at 1 with a flat part, has a shallow valley between 1 and 2, and is flat again at 2.")


@figure("t8-dliu-hermite-function", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.25, 2.5, -0.085, 0.19)
    pts = [(i / 100, f(i / 100)) for i in range(101)]
    c.region(pts, color="series1")
    c.axes(-0.2, 2.42, -0.07, 0.18, xlabel="x", ylabel="f(x)", xticks=[1, 2], yticks=[0.1], xticklabels=["1", "2"],
           yticklabels=["0.1"], over=0.01)
    c.path([(x / 200, f(x / 200)) for x in range(-13, 453) if -0.07 < f(x / 200) < 0.17], color="series1", width=1.1)
    for x in (0, 1, 2):
        c.point((x, 0), color="ink")
