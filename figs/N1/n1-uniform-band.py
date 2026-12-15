"""N1, Chapter 14, fig:fs-uniform-band. Uniform convergence keeps the whole graph in a band around the limit.

(a) The band |x| - eps <= y <= |x| + eps with eps = 0.25 (shaded) around f(x) = |x| on [-1, 1], with
f_n(x) = sqrt(x^2 + 1/n^2) for n = 2 and n = 5. The error f_n(x) - |x| is at most 1/n, with equality at x = 0, so f_5
stays in the band and f_2 leaves it near 0. (b) The band -eps <= y <= eps with eps = 0.2 around the limit 0 of x^n on
[0, 1). The graph of x^n leaves the band at x = 0.2^(1/n): at 0.7248 for n = 5 and at 0.9227 for n = 20. For each n
it leaves, so the convergence on [0, 1) is not uniform. The program checks these numbers on a grid.
"""

from mhb.figlib import FULL, figure, style

E1, E2 = 0.25, 0.2


def fn(n, x):
    return (x * x + 1 / n ** 2) ** 0.5


GRID = [-1 + i / 500 for i in range(1001)]
for n in (2, 5, 10, 40):
    err = max(fn(n, x) - abs(x) for x in GRID)
    assert abs(err - 1 / n) < 1e-12 and all(fn(n, x) >= abs(x) for x in GRID)
assert 1 / 5 < E1 < 1 / 2
X5, X20 = E2 ** (1 / 5), E2 ** (1 / 20)
assert abs(X5 - 0.7248) < 1e-4 and abs(X20 - 0.9227) < 1e-4


@figure("n1-uniform-band", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt="Left: a shaded V-shaped band around the graph of the absolute value on the interval from -1 to 1, with two smooth curves above the V; the lower curve stays in the band, the upper one leaves it near 0. Right: a shaded horizontal band around the x-axis from 0 to 1 and two power curves that leave the band at marked points near 0.72 and 0.92.")
def band(a, b):
    a.axes(-1.1, 1.1, -0.3, 1.45, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1], origin=(0, 0), zero="")
    a.region([(-1, 1 - E1), (0, -E1), (1, 1 - E1), (1, 1 + E1), (0, E1), (-1, 1 + E1)], color="accent", k=0.85)
    a.path([(-1, 1), (0, 0), (1, 1)], color="ink", width=style.VECTOR)
    a.function(lambda x: fn(2, x), -1, 1, color="accent", dash="dashed")
    a.function(lambda x: fn(5, x), -1, 1, color="accent")
    a.label((0, fn(2, 0)), "f_2", pos="above right")
    a.label((0.3, fn(5, 0.3)), "f_5", pos="below right")
    a.caption = r"$\sqrt{x^2 + 1/n^2} \to |x|$"
    b.axes(0, 1.1, -0.35, 1.12, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-0.2, 0.2, 1])
    b.region([(0, -E2), (1, -E2), (1, E2), (0, E2)], color="accent", k=0.85)
    b.function(lambda x: x ** 5, 0, 1, color="accent", dash="dashed")
    b.function(lambda x: x ** 20, 0, 1, n=300, color="accent")
    b.point((X5, E2), label=None)
    b.point((X20, E2), label=None)
    b.label((0.86, 0.86 ** 5), "x^5", pos="above left")
    b.label((0.985, 0.985 ** 20), "x^{20}", pos="right")
    b.point((1, 1))
    b.caption = r"$x^n$ leaves the band near 1"
