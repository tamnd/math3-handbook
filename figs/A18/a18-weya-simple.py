"""A18, Chapter 1, fig:weya-simple. The descent of ex:weya-descent on the grid of monomials x^a d^b of A_1(k) (d for
del): P = x + x^2 d, then [d, P] = 1 + 2 x d, then [d, 1 + 2 x d] = 2 d, then [2 d, x] = 2. The main path
x^2 d -> 2 x d -> 2 d -> 2 is drawn in the accent; the term x goes to 1 at the first step and that 1 dies at the second
(dashed, grey). Checked with exact products of normal forms: the three brackets; each bracket with d sends every term
(a, b) with a > 0 to (a - 1, b) and kills the terms with a = 0; the bracket with x sends (a, b) to (a, b - 1); the
last element is the constant 2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from math import comb, factorial  # noqa: E402


def mul(P, Q):
    """The product in A_1 of normal forms {(a, b): coefficient} for x^a d^b."""
    out = {}
    for (a, b), u in P.items():
        for (c, e), v in Q.items():
            for j in range(min(b, c) + 1):
                key = (a + c - j, b + e - j)
                out[key] = out.get(key, 0) + u * v * factorial(j) * comb(b, j) * comb(c, j)
    return {k: v for k, v in out.items() if v}


def bracket(P, Q):
    out = mul(P, Q)
    for k, v in mul(Q, P).items():
        out[k] = out.get(k, 0) - v
    return {k: v for k, v in out.items() if v}


D, X = {(0, 1): 1}, {(1, 0): 1}
P0 = {(1, 0): 1, (2, 1): 1}
P1 = bracket(D, P0)
P2 = bracket(D, P1)
P3 = bracket(P2, X)
assert P1 == {(0, 0): 1, (1, 1): 2}
assert P2 == {(0, 1): 2}
assert P3 == {(0, 0): 2}
for P, Q in ((P0, P1), (P1, P2)):
    assert Q == {(a - 1, b): a * v for (a, b), v in P.items() if a > 0}
assert P3 == {(a, b - 1): b * v for (a, b), v in P2.items() if b > 0}

ALT = ("A grid of dots with an a axis to the right and a b axis upward. The dot x squared del at (2, 1) starts a "
       "path: an arrow labelled with the bracket of del goes left to 2 x del at (1, 1), a second such arrow goes left "
       "to 2 del at (0, 1), and an arrow labelled with the bracket with x goes down to the origin, marked 2. A dashed "
       "grey arrow goes from the dot x at (1, 0) to the origin, where it gives the term 1, which the next bracket "
       "kills.")


@figure("a18-weya-simple", size=(3.7, 2.3), aspect="equal", alt=ALT)
def draw(c):
    NA, NB = 3, 2
    c.grid(0, NA, 0, NB, color="light")
    c.path([(-0.3, -0.55), (NA + 0.55, -0.55)], color="ink", width=style.AXIS, arrow="->")
    c.path([(-0.55, -0.3), (-0.55, NB + 0.55)], color="ink", width=style.AXIS, arrow="->")
    c.label((NA + 0.55, -0.55), "a", pos="right", gap=2)
    c.label((-0.55, NB + 0.55), "b", pos="above", gap=2)
    for x in range(NA + 1):
        c.tick((x, -0.55), (0, 1))
        c.label((x, -0.55), str(x), pos="below", size="footnotesize", gap=2.6)
    for y in range(NB + 1):
        c.tick((-0.55, y), (1, 0))
        c.label((-0.55, y), str(y), pos="left", size="footnotesize", gap=2.6)
    used = {(2, 1), (1, 1), (0, 1), (0, 0), (1, 0)}
    for a in range(NA + 1):
        for b in range(NB + 1):
            if (a, b) not in used:
                c.point((a, b), r=1.2, color="muted")
    s = 0.13
    c.arrow((2 - s, 1), (1 + s, 1), color="accent", width=style.CURVE)
    c.arrow((1 - s, 1), (0 + s, 1), color="accent", width=style.CURVE)
    c.arrow((0, 1 - s), (0, 0 + s), color="accent", width=style.CURVE)
    c.arrow((1 - s, 0), (0 + s, 0), color="muted", width=style.VECTOR, dash="dashed")
    c.label((1.5, 1), r"[\partial, \cdot\,]", pos="above", gap=3, size="footnotesize")
    c.label((0.5, 1), r"[\partial, \cdot\,]", pos="above", gap=3, size="footnotesize")
    c.label((0, 0.5), r"[\,\cdot, x]", pos="right", gap=3, size="footnotesize")
    c.point((2, 1), r"x^2\partial", pos="below", r=1.9, halo=True)
    c.point((1, 1), r"2x\partial", pos="below", r=1.9, halo=True)
    c.point((0, 1), r"2\partial", pos="above left", r=1.9, halo=True)
    c.point((1, 0), "x", pos="below right", r=1.9, color="muted", lcolor="ink")
    c.point((0, 0), r"2", pos="above left", r=2.3, color="accent", lcolor="ink")
    c.label((0, 0), "1", pos="below right", color="muted", gap=3.5)
