"""N1, Chapter 8, fig:mvt-fermat-rule. Horizontal tangents at the interior extrema.

The graph of f(x) = x^3 - 9x^2/2 + 6x on [0, 3], with f'(x) = 3(x - 1)(x - 2). The local maximum f(1) = 5/2 and the
local minimum f(2) = 2 carry horizontal tangent lines. The global extrema f(0) = 0 and f(3) = 9/2 are at the end
points, where f' is 6 and 6. The program checks these values and the shape of the graph.
"""

from mhb.figlib import WIDE, figure, style


def f(x):
    return x ** 3 - 4.5 * x * x + 6 * x


def df(x):
    return 3 * (x - 1) * (x - 2)


assert (f(0), f(1), f(2), f(3)) == (0, 2.5, 2, 4.5)
assert df(0) == 6 and df(3) == 6
xs = [3 * k / 300 for k in range(301)]
assert all(f(x) <= f(1) + 1e-12 for x in xs if 0.5 <= x <= 1.5)
assert all(f(x) >= f(2) - 1e-12 for x in xs if 1.5 <= x <= 2.5)
assert all(0 <= f(x) <= 4.5 for x in xs)


@figure("n1-fermat-rule", size=(WIDE, 2.6), aspect="auto", alt="A cubic curve on the interval from 0 to 3. It rises from height 0 to a hump at x = 1, falls to a dip at x = 2 and rises again to height 4.5 at x = 3. Short horizontal lines touch the hump and the dip.")
def fermat_rule(c):
    c.axes(0, 3.4, 0, 4.9, xticks=[1, 2, 3], yticks=[2, 2.5, 4.5], yticklabels=["2", "", "4.5"])
    c.function(f, 0, 3, color="ink", width=style.CURVE)
    c.segment((0.45, 2.5), (1.55, 2.5), color="accent", width=style.VECTOR)
    c.segment((1.45, 2), (2.55, 2), color="accent", width=style.VECTOR)
    for x in (1, 2, 3):
        c.segment((x, 0), (x, f(x)), color="muted", width=style.CONSTR, dash="dashed")
    c.point((1, 2.5), "(1, 2.5)", pos="above", size="footnotesize")
    c.point((2, 2), "(2, 2)", pos="below right", size="footnotesize")
    c.point((0, 0), r=1.4)
    c.point((3, 4.5), "(3, 4.5)", pos="left", size="footnotesize")
