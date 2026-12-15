"""D1, Chapter 16, fig:big-o-definition. The meaning of f(n) = O(g(n)).

The sequence f(n) = n + 10 + 1.5 sin(1.3 n) is drawn as dots for n = 1, ..., 24, the function g(n) = n as a thin grey
line and C g(n) = 2n as a dashed line. For small n the dots lie above g and above C g; from n_0 = 12 on they stay below
C g. The method: the program checks that f(n) > 2n for some n < 12, that f(11) > 22, and that f(n) <= 2n for all n
from 12 to 1000, so that C = 2 and n_0 = 12 witness f(n) = O(n).
"""

import math

from mhb.figlib import FULL, figure, style

C = 2.0
N0 = 12
NMAX = 24


def f(n):
    return n + 10 + 1.5 * math.sin(1.3 * n)


def g(n):
    return float(n)


assert f(N0 - 1) > C * g(N0 - 1)
assert all(f(n) > g(n) for n in range(1, NMAX + 1))
assert all(abs(f(n)) <= C * g(n) for n in range(N0, 1001))

ALT = ("A plot over n from 1 to 24. A grey line g rises slowly, and a dashed line C g rises twice as fast. Dots for "
       "the sequence f start near 11, above both lines, and rise slowly. The dashed line overtakes the dots, and "
       "from the marked place n_0 = 12 on all dots lie below the dashed line, though still above g.")


@figure("d1-big-o-definition", size=(FULL * 0.9, 2.1), aspect="auto", alt=ALT)
def big_o(c):
    c.axes(0, NMAX + 1, 0, 50, xlabel="n", ylabel="", xticks=[N0], xticklabels=["n_0"], yticks=())
    c.curve([(0, 0), (NMAX + 0.5, g(NMAX + 0.5))], color="muted", width=style.VECTOR)
    c.curve([(0, 0), (NMAX + 0.5, C * g(NMAX + 0.5))], color="ink", width=style.VECTOR, dash="dashed")
    c.label((NMAX + 0.5, g(NMAX + 0.5)), "g(n)", pos="right", size="footnotesize", color="muted")
    c.label((NMAX + 0.5, C * g(NMAX + 0.5)), "C g(n)", pos="right", size="footnotesize")
    for n in range(1, NMAX + 1):
        c.point((n, f(n)), color="accent", r=1.6)
    c.label((NMAX, f(NMAX)), "f(n)", pos="below right", size="footnotesize", color="accent")
    c.segment((N0, 0), (N0, C * N0 + 6), color="muted", width=style.CONSTR, dash="dotted")
