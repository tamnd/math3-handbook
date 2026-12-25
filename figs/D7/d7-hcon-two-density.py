"""D7, Chapter 12, fig:hcon-two-density. Five graphs with the maximum of (e - 1)/(v - 2) over the subgraphs with at least three
vertices. Checked: the five values, the subgraph with thick edges attains the value, and in the graph with four edges only the
triangle attains it."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from fractions import Fraction  # noqa: E402
from itertools import combinations  # noqa: E402


def ring(n, turn=0.0):
    return [(0.75 * math.cos(2 * math.pi * k / n + turn), 0.75 * math.sin(2 * math.pi * k / n + turn)) for k in range(n)]


def cycle(n):
    return [(k, (k + 1) % n) for k in range(n)]


def best(edges):
    """The 2-density and the edge sets that attain it."""
    value, where = Fraction(0), []
    for k in range(1, len(edges) + 1):
        for s in combinations(edges, k):
            v = len({x for e in s for x in e})
            if v >= 3:
                d = Fraction(k - 1, v - 2)
                if d > value:
                    value, where = d, []
                if d == value:
                    where.append(set(s))
    return value, where


T = ring(3, math.pi / 2)
GRAPHS = [
    ("C_6", ring(6), cycle(6), Fraction(5, 4)),
    ("C_4", ring(4, math.pi / 4), cycle(4), Fraction(3, 2)),
    ("K_3", T, cycle(3), Fraction(2)),
    ("H", T + [(0.85, 0.75)], cycle(3) + [(0, 3)], Fraction(2)),
    ("K_4", ring(4, math.pi / 4), list(combinations(range(4), 2)), Fraction(5, 2)),
]
for _, _, e, d in GRAPHS:
    value, where = best(e)
    assert value == d and len(where) == 1

ALT = ("Five small graphs in a row: a cycle with six edges, a cycle with four edges, a triangle, a triangle with one more edge at "
       "one corner, and a complete graph on four points. The edges are thick, but the extra edge of the fourth graph is thin. "
       "Below are the values 5/4, 3/2, 2, 2 and 5/2 and the powers of n with the exponents -4/5, -2/3, -1/2, -1/2 and -2/5.")
assert [-1 / d for _, _, _, d in GRAPHS] == [Fraction(-4, 5), Fraction(-2, 3), Fraction(-1, 2), Fraction(-1, 2), Fraction(-2, 5)]


def tex(d):
    return str(d.numerator) if d.denominator == 1 else r"\tfrac{%d}{%d}" % (d.numerator, d.denominator)


@figure("d7-hcon-two-density", size=(FULL, 1.95), aspect="equal", alt=ALT)
def draw(c):
    for i, (name, at, edges, d) in enumerate(GRAPHS):
        x = 2.45 * i
        thick = best(edges)[1][0]
        for e in edges:
            a, b = (at[v] for v in e)
            on = e in thick
            c.polyline([(x + a[0], a[1]), (x + b[0], b[1])], color="accent" if on else "ink", width=2.0 if on else style.AXIS)
        for a, b in at:
            c.point((x + a, b), r=2.0)
        c.label((x, -1.25), name, pos="center", size="footnotesize")
        c.label((x, -1.8), "m_2 = " + tex(d), pos="center", size="footnotesize")
        c.label((x, -2.4), "n^{-%d/%d}" % (d.denominator, d.numerator), pos="center", size="footnotesize")
