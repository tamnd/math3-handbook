"""N12, Chapter 6, fig:qfrm-friedrichs. The lower bounds of five self-adjoint extensions of -d^2/dx^2 on (0, 1).

The first eigenvalues: Dirichlet pi^2; Robin with h = 10, from k tan(k/2) = h; Neumann 0; Robin with h = -2, from
kappa tanh(kappa/2) = -h for the eigenvalue -kappa^2; Krein 0, with the eigenfunctions 1 and x. The program solves
the two equations by bisection and checks 6.9047 and -5.7569, the values of Chapter 2.
"""

import math

from mhb.figlib import FULL, figure


def bisect(f, a, b):
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2
        if fa * f(m) <= 0:
            b = m
        else:
            a, fa = m, f(m)
    return (a + b) / 2


K10 = bisect(lambda k: k * math.sin(k / 2) - 10 * math.cos(k / 2), 1e-9, math.pi)
ROBIN10 = K10 * K10
KAP = bisect(lambda c: c * math.sinh(c / 2) - 2 * math.cosh(c / 2), 1e-9, 10)
ROBINM2 = -KAP * KAP
assert round(ROBIN10, 4) == 6.9047 and round(ROBINM2, 4) == -5.7569
P2 = math.pi**2
ROWS = [("Dirichlet = Friedrichs", P2, ""), ("Robin, $h = 10$", ROBIN10, ""), ("Neumann", 0.0, ""),
        ("Robin, $h = -2$", ROBINM2, ""), ("Krein", 0.0, r"\times 2")]

ALT = ("A horizontal axis from -7 to 11 with five rows above it, one for each extension. Each row has one dot at its "
       "first eigenvalue: Dirichlet at pi squared, about 9.87; Robin with h = 10 at 6.90; Neumann at 0; Robin with "
       "h = -2 at -5.76; Krein at 0, marked times 2. A dashed vertical line at pi squared marks the lower bound of "
       "the operator on test functions; only the Dirichlet dot lies on it.")


@figure("n12-qfrm-friedrichs", size=(FULL, 2.3), aspect="auto", alt=ALT)
def friedrichs(c):
    c.axes(-7, 11, 0, 5.6, xlabel=r"\lambda", ylabel="", xticks=[-5, 0, 5, 10], yticks=(), origin=(0, 0),
           over=0.4, zero="")
    c.helper((P2, 0), (P2, 5.6))
    c.label((P2, 5.6), r"\pi^2", pos="above", size="scriptsize")
    for i, (name, val, mult) in enumerate(ROWS):
        y = 5 - i
        c.construction((-7, y), (11, y))
        c.point((val, y), color="accent", r=2.0)
        c.text((-7, y), name, pos="above right", size="scriptsize", gap=1.5)
        if mult:
            c.label((val, y), mult, pos="above right", size="scriptsize", gap=3)
