"""F1, Chapter 11, fig:peano-chain. A Peano system and three systems that break one axiom each.

Each row is a set with a start element and a successor function, drawn as dots and arrows. Row (a) is N with n + 1.
Row (b) sends 3 back to 1, so two elements have the same successor. Row (c) sends 2 back to 0, so 0 is a successor.
Row (d) adds a second chain of halves that no chain of steps from 0 reaches. The method: the program stores each
system as a dictionary on its first elements and tests the three axioms of the text on it, and it checks that each
of rows (b), (c) and (d) breaks exactly the axiom that its caption names.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

N = 6


def injective(s):
    return len(set(s.values())) == len(s)


def zero_not_successor(s, z):
    return z not in s.values()


def reached(s, z, dom):
    """The elements of dom that a chain of steps from z reaches."""
    seen, x = set(), z
    while x in dom and x not in seen:
        seen.add(x)
        x = s.get(x)
    return seen


a = {n: n + 1 for n in range(N)}
b = {0: 1, 1: 2, 2: 3, 3: 1}
c3 = {0: 1, 1: 2, 2: 0}
halves = [Fr(2 * k + 1, 2) for k in range(N - 1)]
d = {**a, **{h: h + 1 for h in halves}}

assert injective(a) and zero_not_successor(a, 0) and reached(a, 0, set(a)) == set(a)
assert not injective(b) and zero_not_successor(b, 0) and reached(b, 0, set(b)) == set(b)
assert injective(c3) and not zero_not_successor(c3, 0) and reached(c3, 0, set(c3)) == set(c3)
assert injective(d) and zero_not_successor(d, 0) and reached(d, 0, set(d)) == set(a)

ALT = ("Four rows of dots joined by arrows. Row a: 0, 1, 2, 3, 4, 5 and dots, each arrow to the next number. Row b: "
       "0, 1, 2, 3, and an arrow from 3 back to 1. Row c: 0, 1, 2, and an arrow from 2 back to 0. Row d: the chain "
       "0, 1, 2, 3, 4, 5 and dots, and below it a second chain 1/2, 3/2, 5/2, 7/2, 9/2 and dots, not joined to the "
       "first.")

G = 0.62          # the gap between two dots
X0 = 0.55         # the x of the first dot
ROWS = [0.0, -0.62, -1.24, -1.86]
NOTE = 4.7        # the x of the notes on the right


def chain(c, xs, y, labels, color="ink", more=False):
    for x, lab in zip(xs, labels):
        c.point((x, y), color=color, r=1.6)
        c.label((x, y), lab, pos="above", gap=3.0, color=color, size="footnotesize")
    for x0, x1 in zip(xs, xs[1:]):
        c.arrow((x0 + 0.08, y), (x1 - 0.08, y), color=color, width=style.CTRL)
    if more:
        c.arrow((xs[-1] + 0.08, y), (xs[-1] + G - 0.2, y), color=color, width=style.CTRL)
        c.label((xs[-1] + G - 0.05, y), r"\cdots", pos="right", gap=1.0, color=color)


def back(c, x_from, x_to, y, color="accent"):
    """A curved arrow under the row from x_from back to x_to."""
    import numpy as np
    p, q = np.array([x_from, y - 0.06]), np.array([x_to, y - 0.06])
    mid = (p + q) / 2 + np.array([0.0, -0.32])
    ts = np.linspace(0, 1, 30)
    pts = [(1 - t) ** 2 * p + 2 * (1 - t) * t * mid + t * t * q for t in ts]
    c.path(pts, color=color, width=style.CTRL, arrow="->")


@figure("f1-peano-chain", size=(FULL, 2.55), alt=ALT)
def peano(c):
    xs = [X0 + G * k for k in range(N)]
    for tag, y in zip("abcd", ROWS):
        c.text((0.0, y), f"({tag})", pos="center", size="footnotesize")
    chain(c, xs, ROWS[0], [str(n) for n in range(N)], more=True)
    c.text((NOTE, ROWS[0]), "a Peano system", pos="right", size="footnotesize", color="muted")
    chain(c, xs[:4], ROWS[1], ["0", "1", "2", "3"])
    back(c, xs[3], xs[1], ROWS[1])
    c.text((NOTE, ROWS[1]), "s(0) = s(3): s is not injective", pos="right", size="footnotesize", color="muted")
    chain(c, xs[:3], ROWS[2], ["0", "1", "2"])
    back(c, xs[2], xs[0], ROWS[2])
    c.text((NOTE, ROWS[2]), "0 = s(2): 0 is a successor", pos="right", size="footnotesize", color="muted")
    chain(c, xs, ROWS[3], [str(n) for n in range(N)], more=True)
    hx = [x + G / 2 for x in xs[:N - 1]]
    chain(c, hx, ROWS[3] - 0.42, [rf"\tfrac{{{h.numerator}}}{{2}}" for h in halves], color="accent", more=True)
    c.text((NOTE, ROWS[3] - 0.2), "an extra chain: induction fails", pos="right", size="footnotesize",
           color="muted")
