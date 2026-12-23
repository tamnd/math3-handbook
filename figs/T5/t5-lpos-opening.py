"""T5, Chapter 10, fig:lpos-opening. The places of Q and of F_3(t) as bars, with the logarithm of the number of
elements of the residue field as height.

The monic irreducible polynomials of degree 2 over F_3 are found by a search for roots.
"""

import itertools
from math import log2

from mhb.figlib import FULL, figure

QUADRATIC = [(b, c) for b, c in itertools.product(range(3), repeat=2) if all((x * x + b * x + c) % 3 for x in range(3))]
assert QUADRATIC == [(0, 1), (1, 2), (2, 2)]
PRIMES = [n for n in range(2, 12) if all(n % d for d in range(2, n))]
assert PRIMES == [2, 3, 5, 7, 11]

LEFT = [(0.9 * k, n, str(n), rf"\mathbb{{Q}}_{{{n}}}") for k, n in enumerate(PRIMES)]
RIGHT = [(7.3, 3, r"\infty"), (8.4, 3, "t"), (9.5, 3, "t+1"), (10.6, 3, "t+2"),
         (12.1, 9, "t^2+1"), (13.9, 9, "t^2+t+2"), (15.7, 9, "t^2+2t+2")]

ALT = ("Two groups of bars. On the left the places 2, 3, 5, 7 and 11 of Q with bars of the height log 2 to log 11, and "
       "the place infinity with no bar and the completion R. On the right the places infinity, t, t+1 and t+2 of F_3(t) "
       "with equal bars marked 3, and three quadratic polynomials with equal bars marked 9.")


def bar(c, x, n):
    h = 0.75 * log2(n)
    c.region([(x - 0.26, 0), (x + 0.26, 0), (x + 0.26, h), (x - 0.26, h)], color="accent", edge="accent", width=0.6)
    c.label((x, h + 0.28), str(n), pos="center", size="scriptsize", gap=0)


@figure("t5-lpos-opening", size=(FULL, 2.45), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.8, 17.0, -2.1, 4.0)
    for x, n, name, field in LEFT:
        bar(c, x, n)
        c.label((x, -0.4), name, pos="center", size="scriptsize", gap=0)
        c.label((x, -1.35), field, pos="center", size="scriptsize", color="muted", gap=0)
    c.label((4.5, 0.25), r"\cdots", pos="center", size="scriptsize", gap=0)
    c.label((5.3, -0.4), r"\infty", pos="center", size="scriptsize", gap=0)
    c.label((5.3, -1.35), r"\mathbb{R}", pos="center", size="scriptsize", color="muted", gap=0)
    for x, n, name in RIGHT:
        bar(c, x, n)
        c.label((x, -0.4), name, pos="center", size="scriptsize", gap=0)
    c.label((16.7, 0.25), r"\cdots", pos="center", size="scriptsize", gap=0)
    c.label((7.3, -1.35), r"\mathbb{F}_3((\frac1t))", pos="center", size="scriptsize", color="muted", gap=0)
    c.label((9.5, -1.35), r"\mathbb{F}_3((P))", pos="center", size="scriptsize", color="muted", gap=0)
    c.label((13.9, -1.35), r"\mathbb{F}_9((P))", pos="center", size="scriptsize", color="muted", gap=0)
    c.segment((8.1, -0.85), (10.9, -0.85), color="muted", width=0.6)
    c.segment((11.5, -0.85), (16.4, -0.85), color="muted", width=0.6)
    c.segment((-0.5, 0), (5.7, 0), color="ink", width=0.9)
    c.segment((6.8, 0), (17.0, 0), color="ink", width=0.9)
    c.label((2.4, 3.7), r"\mathbb{Q}", pos="center", size="footnotesize", gap=0)
    c.label((11.4, 3.7), r"\mathbb{F}_3(t)", pos="center", size="footnotesize", gap=0)
