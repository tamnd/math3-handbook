"""N6, Chapter 9, fig:radn-jordan. The Jordan decomposition of the opening signed measure.

nu = f m with f(x) = pi cos(pi x) + 1/2 on [0, 3]. The curves are x -> nu+([0, x]) = int_0^x f+ and
x -> nu-([0, x]) = int_0^x f-, with their difference F(x) = sin(pi x) + x/2 dashed and their sum |nu|([0, x]).

The program finds both parts in closed form from the zeros of f, checks them against midpoint sums, and checks the
totals nu+(X) = 3c + 3a/2, about 3.788, and |nu|(X), about 6.076.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return math.pi * math.cos(math.pi * x) + 0.5


def F(x):
    return math.sin(math.pi * x) + x / 2


a = math.acos(-1 / (2 * math.pi)) / math.pi
Z = [0, a, 2 - a, 2 + a, 3]


def plus(x):
    s = 0.0
    for lo, hi in zip(Z, Z[1:]):
        if f((lo + hi) / 2) > 0 and x > lo:
            s += F(min(x, hi)) - F(lo)
    return s


def minus(x):
    return plus(x) - F(x)


c = math.sqrt(1 - 1 / (4 * math.pi ** 2))
assert abs(plus(3) - (3 * c + 1.5 * a)) < 1e-12
assert abs(plus(3) - 3.788) < 1e-3 and abs(minus(3) - 2.288) < 1e-3 and abs(plus(3) + minus(3) - 6.076) < 1e-3
for x in (0.8, 2.2, 3.0):
    n = 30000
    sp = sum(max(f((i + 0.5) * x / n), 0) for i in range(n)) * x / n
    assert abs(sp - plus(x)) < 1e-4, (x, sp)

ALT = ("One graph on the interval from 0 to 3. Two increasing curves: nu plus rises, stays flat, rises again and "
       "ends at about 3.79; nu minus is flat at 0 first, rises while nu plus is flat, is flat again and rises at the "
       "end to about 2.29. A dashed wave is their difference, and a top curve, their sum, ends at about 6.08.")


@figure("n6-radn-jordan", size=(FULL * 0.75, 2.3), aspect="auto", alt=ALT)
def jordan(p):
    p.axes(0, 3.15, -0.5, 6.5, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[2, 4, 6], over=0.15)
    for z in Z[1:4]:
        p.helper((z, 0), (z, plus(z) + minus(z)))
    p.function(lambda x: plus(x) + minus(x), 0, 3, n=300, color="ink", width=0.8)
    p.function(plus, 0, 3, n=300, color="accent", width=1.2)
    p.function(minus, 0, 3, n=300, color="muted", width=1.2)
    p.function(F, 0, 3, n=300, color="ink", width=0.6, dash="dashed")
    p.label((3, plus(3) + minus(3)), r"|\nu|", pos="right", size="small")
    p.label((3, plus(3)), r"\nu^+", pos="right", size="small")
    p.label((3, minus(3)), r"\nu^-", pos="right", size="small")
    p.label((3, F(3)), "F", pos="right", size="small")
