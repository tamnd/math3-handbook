"""N7, Chapter 1, fig:bsp-interpolants. The function x^2 and its Faber-Schauder interpolants.

The interpolant L_n f of level n is the broken line through the points (m/2^n, f(m/2^n)), m = 0, ..., 2^n. For
f(x) = x^2 the gap L_n f - f on an interval of length h = 2^(-n) is an arch (x - u)(v - x) of height h^2/4, so
||L_n f - f|| = 4^(-n-1). Left: x^2 with L_1 and L_2. Right: the gaps L_n f - f for n = 1, 2, 3, 4, curves of arches of
the heights 1/16, 1/64, 1/256 and 1/1024. The program computes the interpolants from the Faber-Schauder coefficients
f(midpoint) - (f(left) + f(right))/2 and checks the errors on a fine grid.
"""

from mhb.figlib import FULL, figure


def f(x):
    return x * x


def hat(j, k, x):
    a, b = k / 2 ** j, (k + 1) / 2 ** j
    m = (a + b) / 2
    if x <= a or x >= b:
        return 0.0
    return (x - a) / (m - a) if x <= m else (b - x) / (b - m)


def coefficients(n):
    """a_0, a_1 and the coefficients of the hats of levels 0 to n - 1."""
    c = {"a0": f(0), "a1": f(1) - f(0)}
    for j in range(n):
        for k in range(2 ** j):
            a, b = k / 2 ** j, (k + 1) / 2 ** j
            c[(j, k)] = f((a + b) / 2) - (f(a) + f(b)) / 2
    return c


def interp(n, x):
    c = coefficients(n)
    return c["a0"] + c["a1"] * x + sum(v * hat(*key, x) for key, v in c.items() if isinstance(key, tuple))


GRID = [i / 4096 for i in range(4097)]
for n in range(1, 5):
    for m in range(2 ** n + 1):
        assert abs(interp(n, m / 2 ** n) - f(m / 2 ** n)) < 1e-14    # it interpolates at the nodes
    err = max(interp(n, x) - f(x) for x in GRID)
    assert abs(err - 4.0 ** (-n - 1)) < 1e-14
    assert all(v == -(4.0 ** (-key[0] - 1)) for key, v in coefficients(n).items() if isinstance(key, tuple))

ALT = ("Two panels. Left: on the interval from 0 to 1, the parabola y = x squared, the broken line L_1 with corners at "
       "x = 0, 1/2 and 1, and the broken line L_2 with corners at the quarters; both lie above the parabola and touch "
       "it at their corners. Right: the gaps between the broken lines L_1 to L_4 and the parabola, drawn on the same "
       "axes. The curve for L_1 has 2 arches of height 1/16, and each next curve has twice as many arches, a quarter as "
       "high.")


@figure("n7-bsp-interpolants", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def interpolants(left, right):
    left.axes(0, 1.05, 0, 1.1, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    left.function(f, 0, 1, n=200, color="ink", width=1.2)
    left.path([(m / 2, f(m / 2)) for m in range(3)], color="series1", width=0.9, dash="dashed")
    left.path([(m / 4, f(m / 4)) for m in range(5)], color="series2", width=0.9)
    left.label((0.25, interp(1, 0.25)), "L_1", pos="above left", size="scriptsize", color="series1", gap=2)
    left.label((0.875, interp(2, 0.875)), "L_2", pos="below right", size="scriptsize", color="series2", gap=3)
    left.label((0.7, f(0.7)), "x^2", pos="below right", size="scriptsize", gap=2)
    left.caption = "the interpolants"
    right.axes(0, 1.05, 0, 0.075, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1 / 64, 1 / 16],
               yticklabels=[r"\tfrac{1}{64}", r"\tfrac{1}{16}"], over=0.004)
    dashes = ["dashed", "solid", "dotted", "solid"]
    for n in range(1, 5):
        pts = [(x, interp(n, x) - f(x)) for x in GRID[::4]]
        right.path(pts, color=f"series{n}", width=0.9, dash=dashes[n - 1])
        if n < 3:                                  # the arches of L_3 and L_4 are too low to carry a label
            right.label((0.5 / 2 ** n, 4.0 ** (-n - 1)), f"L_{n}", pos="above", size="scriptsize",
                        color=f"series{n}", gap=1.5)
    right.caption = "the gaps $L_n f - f$, $n = 1, \\dots, 4$"
