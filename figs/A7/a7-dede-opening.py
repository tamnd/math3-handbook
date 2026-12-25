"""A7, Chapter 10, fig:dede-opening. The ideals P = (2, 1 + sqrt(-5)) and Q = (3, 1 + sqrt(-5)) of Z[sqrt(-5)] as lattices.

The number a + b sqrt(-5) sits at (a, b sqrt(5)). It lies in P exactly when a = b modulo 2, and in Q exactly when
a = b modulo 3. The program checks both conditions against the ideals: it spans them over Z by the products of the
generators with 1 and sqrt(-5). The window has six columns, so exactly 1/2 and 1/3 of its points are filled.
"""

import math

from mhb.figlib import WIDE, figure


def times_root(u):
    return (-5 * u[1], u[0])


def span(gens, n):
    """The integer combinations with coefficients at most n of the generators of an ideal and their multiples by sqrt(-5)."""
    vs = [v for g in gens for v in (g, times_root(g))]
    out = {(0, 0)}
    for v in vs:
        out = {(x + k * v[0], y + k * v[1]) for x, y in out for k in range(-n, n + 1)}
    return out


COLS, ROWS = range(-2, 4), range(-2, 3)
WINDOW = [(a, b) for a in COLS for b in ROWS]
P = {u for u in WINDOW if (u[0] - u[1]) % 2 == 0}
Q = {u for u in WINDOW if (u[0] - u[1]) % 3 == 0}
assert P == span([(2, 0), (1, 1)], 6) & set(WINDOW) and Q == span([(3, 0), (1, 1)], 6) & set(WINDOW)
assert 2 * len(P) == len(WINDOW) and 3 * len(Q) == len(WINDOW)

ALT = ("Two copies of a rectangular lattice in the complex plane with five rows of six points. Left, labeled P: every "
       "second point is filled, like a chessboard, with 0, 2 and 1 + sqrt(-5) labeled. Right, labeled Q: one point in "
       "three is filled, with 0, 3 and 1 + sqrt(-5) labeled. The other points are hollow.")

COL = "accent"
S = math.sqrt(5)


def lattice(c, ideal, m, name):
    c.segment((-2.4, 0), (3.4, 0), color="muted", width=0.4)
    c.segment((0, -2.2 * S), (0, 2.2 * S), color="muted", width=0.4)
    for a, b in WINDOW:
        c.point((a, b * S), color=COL, hollow=(a, b) not in ideal, r=2.0)
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.label((m, 0), str(m), pos="below", size="footnotesize")
    c.label((1, S), r"1 + \sqrt{-5}", pos="above", size="footnotesize")
    c.label((0.5, -2.35 * S), name, pos="below", size="small")


@figure("a7-dede-opening", size=(WIDE * 1.1, 2.5), panels=2, alt=ALT)
def opening(left, right):
    lattice(left, P, 2, r"P = (2, 1 + \sqrt{-5})")
    lattice(right, Q, 3, r"Q = (3, 1 + \sqrt{-5})")
