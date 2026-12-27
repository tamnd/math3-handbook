"""S11, Chapter 12, fig:how-reduce. Three equations brought to the form ax = b by the moves of Chapter 5. Each side is a linear
expression p x + q, computed here from the brackets; then a = (left p) - (right p) and b = (right q) - (left q)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

from mhb.figlib import figure  # noqa: E402

# (TeX of the equation, left side as a function, right side as a function)
EQS = [
    ("5x - 2(x - 4) = x + 2", lambda x: 5 * x - 2 * (x - 4), lambda x: x + 2),
    ("3(x + 2) - x = 2x + 1", lambda x: 3 * (x + 2) - x, lambda x: 2 * x + 1),
    ("4(x - 1) + 2 = 2(2x - 1)", lambda x: 4 * (x - 1) + 2, lambda x: 2 * (2 * x - 1)),
]


def coeffs(f):
    q = Fraction(f(0))
    p = Fraction(f(1)) - q
    assert all(Fraction(f(t)) == p * t + q for t in range(-3, 4))   # the side is linear
    return p, q


ALT = ("A table of three equations with the form a x equals b, the numbers a and b, and the solutions. The first "
       "equation becomes 2x equals minus 6, with the solution minus 3. The second becomes 0x equals minus 5, with "
       "no solution. The third becomes 0x equals 0, and every number is a solution.")


@figure("s11-how-reduce", alt=ALT)
def tikz(_canvas) -> str:
    rows = [["{equation}", "{form $ax = b$}", "a", "b", "{solutions}"]]
    for tex, f, g in EQS:
        (p1, q1), (p2, q2) = coeffs(f), coeffs(g)
        a, b = p1 - p2, q2 - q1
        if a != 0:
            sol = f"x = {num(b / a)}"
            assert f(b / a) == g(b / a)
        elif b == 0:
            sol = "{every number}"
            assert all(f(t) == g(t) for t in range(-3, 4))
        else:
            sol = "{none}"
        rows.append([tex, f"{num(a)}x = {num(b)}", num(a), num(b), sol])
    return table(0, 0, rows, [4.0, 2.4, 0.8, 0.8, 2.6], head_col=False, shade={(0, j) for j in range(5)})
