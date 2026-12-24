"""N1, Chapter 11, fig:ftc-substitution-stretch. A change of variable stretches the axis and keeps the area.

The substitution u = g(x) = x^2 / 2 maps [0, 2] onto [0, 2]. Panel (a) shades the region under f(g(x)) g'(x) on
[0, 2], with f(u) = 1 + 0.6 u - 0.2 u^2 and g'(x) = x. Panel (b) shades the region under f on [g(0), g(2)] = [0, 2].
The marks x_k = k/4 are equally spaced in (a), and their images u_k = g(x_k) in (b) crowd near 0 and spread out near 2;
the factor g'(x) makes up for the stretch. Both areas are 8/3. The program checks both integrals with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style


def f(u):
    return 1 + 0.6 * u - 0.2 * u * u


def g(x):
    return x * x / 2


def h(x):
    return f(g(x)) * x


LEFT = Fr(2) ** 2 / 2 + Fr(3, 10) * Fr(2) ** 4 / 4 - Fr(1, 20) * Fr(2) ** 6 / 6   # x + 0.3 x^3 - 0.05 x^5 on [0, 2]
RIGHT = Fr(2) + Fr(3, 10) * Fr(2) ** 2 - Fr(1, 5) * Fr(2) ** 3 / 3                  # 1 + 0.6 u - 0.2 u^2 on [0, 2]
assert LEFT == RIGHT == Fr(8, 3)
XS = [k / 4 for k in range(9)]


@figure("n1-substitution-stretch", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: the region under a rising curve on [0, 2], with nine equally spaced marks on the x axis. Right: the region under a low hump on [0, 2], with the images of the marks, crowded near 0 and spread out near 2. The two regions have the same area.")
def stretch(p, q):
    p.axes(0, 2.25, 0, 3.0, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2])
    xs = [2 * i / 100 for i in range(101)]
    p.region([(0, 0)] + [(x, h(x)) for x in xs] + [(2, 0)], k=0.7)
    p.function(h, 0, 2.05)
    q.axes(0, 2.25, 0, 3.0, xlabel="u", ylabel="y", xticks=[1, 2], yticks=[1, 2])
    q.region([(0, 0)] + [(u, f(u)) for u in xs] + [(2, 0)], k=0.7)
    q.function(f, 0, 2.05)
    for x in XS:
        p.segment((x, 0), (x, h(x)), color="ink", width=style.CONSTR * 0.7)
        q.segment((g(x), 0), (g(x), f(g(x))), color="ink", width=style.CONSTR * 0.7)
    p.caption = r"$f(g(x))\, g'(x)$ on $[0, 2]$"
    q.caption = r"$f(u)$ on $[g(0), g(2)]$"
