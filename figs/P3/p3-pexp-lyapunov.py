"""P3, Chapter 2, fig:pexp-lyapunov. The norms p -> (E|X|^p)^{1/p} grow with p (Lyapunov's inequality).

The exact norms of three laws for 0.1 <= p <= 6: the uniform law on [0, 1], (1/(p + 1))^{1/p}, which rises to its
essential supremum 1; the standard normal law, (2^{p/2} Γ((p + 1)/2) / sqrt(π))^{1/p}; and the exponential law of
mean 1, Γ(p + 1)^{1/p}, which grows like p/e. The program checks that each curve is nondecreasing on the grid, and
the values 1/2 (uniform, p = 1), 1 (normal, p = 2) and 1 (exponential, p = 1).
"""

import math

from mhb.figlib import FULL, figure


def uniform(p):
    return (1 / (p + 1)) ** (1 / p)


def normal(p):
    return math.exp((p / 2 * math.log(2) + math.lgamma((p + 1) / 2) - 0.5 * math.log(math.pi)) / p)


def expo(p):
    return math.exp(math.lgamma(p + 1) / p)


PS = [0.1 + i * 0.05 for i in range(119)]
for f in (uniform, normal, expo):
    ys = [f(p) for p in PS]
    assert all(y1 <= y2 + 1e-12 for y1, y2 in zip(ys, ys[1:]))
assert abs(uniform(1) - 0.5) < 1e-12 and abs(normal(2) - 1) < 1e-12 and abs(expo(1) - 1) < 1e-12

ALT = ("Three increasing curves against p from 0 to 6. The lowest, for the uniform law, rises from near 0.4 to about "
       "0.7. The middle one, for the standard normal law, passes 1 at p = 2. The top one, for the exponential law, "
       "passes 1 at p = 1 and climbs to about 3 at p = 6.")


@figure("p3-pexp-lyapunov", size=(4.2, 2.3), aspect="auto", alt=ALT)
def lyapunov(c):
    c.axes(0, 6.3, 0, 3, xlabel="p", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1, 2, 3], origin=(0, 0),
           over=0.1)
    for f, col, name, p in ((uniform, "series1", "uniform", 5.0), (normal, "series2", "normal", 5.0),
                            (expo, "series3", "exponential", 4.4)):
        c.curve([(q, f(q)) for q in PS], color=col)
        c.text((p, f(p)), name, pos="above left" if name != "uniform" else "below", size="footnotesize", color=col)
    c.point((1, 0.5), color="series1", r=1.3)
    c.point((2, 1), color="series2", r=1.3)
    c.point((1, 1), color="series3", r=1.3)
