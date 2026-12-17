"""N10, Chapter 2, fig:hgr-cutoff. The cut-off function and a cut-off map.

chi(s) = 1 for s <= 1, 0 for s >= 2 and 1 - 3(s - 1)^2 + 2(s - 1)^3 in between; it is C^1 with |chi'| <= 3/2. For
f(x, y) = (x/2, 2y + x^2) the nonlinear part is F = (0, x^2), and the cut-off with r = 0.5 is chi(|z|/r) F(z). On
the x axis the second coordinate of f(x, 0) is x^2 and that of the cut-off map is chi(|x|/0.5) x^2: they agree for
|x| <= 0.5 and the second vanishes for |x| >= 1. The program checks these facts and the bound on chi'.
"""

from mhb.figlib import FULL, figure, style


def chi(s):
    if s <= 1:
        return 1.0
    if s >= 2:
        return 0.0
    u = s - 1
    return 1 - 3 * u * u + 2 * u ** 3


R = 0.5
h = 1e-6
D = [(chi(1 + k / 1000 + h) - chi(1 + k / 1000 - h)) / (2 * h) for k in range(1, 1000)]
assert max(abs(d) for d in D) <= 1.5 + 1e-6 and abs(min(D) + 1.5) < 1e-4
assert abs((chi(1 + h) - chi(1)) / h) < 1e-5 and abs((chi(2) - chi(2 - h)) / h) < 1e-5


def g(x):
    return chi(abs(x) / R) * x * x


assert all(g(x) == x * x for x in [i / 100 for i in range(-50, 51)])
assert all(g(x) == 0 for x in [1 + i / 100 for i in range(60)])

ALT = ("Two graphs. Left: the cut-off function, equal to 1 from 0 to 1, falling smoothly to 0 at 2 and 0 after "
       "that. Right: the parabola x squared in grey, and in accent the curve that follows the parabola between "
       "-0.5 and 0.5, bends down to 0 at -1 and 1, and is 0 outside.")


@figure("n10-hgr-cutoff", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def cutoff(a, b):
    a.axes(0, 2.6, 0, 1.2, xticks=[1, 2], yticks=[1], xlabel="s", ylabel="")
    a.function(chi, 0, 2.6, n=261, color="accent", width=style.CURVE)
    a.caption = r"$\chi(s)$"
    b.axes(-1.5, 1.5, 0, 1.2, xticks=[-1, -0.5, 0.5, 1], yticks=[1], ylabel="")
    b.function(lambda x: x * x, -1.1, 1.1, color="muted", width=style.VECTOR)
    b.function(g, -1.5, 1.5, n=601, color="accent", width=style.CURVE)
    b.caption = r"$x^2$ and $\chi(|x|/r)\, x^2$"
