"""S11, Chapter 10, fig:ine-moves-table. The inequality 2 < 5 after each move, computed with exact fractions. The
sign of each row is found by comparing the two computed sides; the shaded rows are those where it turns round, and
the program asserts that these are exactly the moves that multiply or divide by a negative number."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

A, B = 2, 5
MOVES = [("{add $3$}", lambda v: v + 3), ("{take away $7$}", lambda v: v - 7), ("{multiply by $3$}", lambda v: 3 * v),
         ("{divide by $2$}", lambda v: Fraction(v, 2)), ("{multiply by $-1$}", lambda v: -v),
         ("{multiply by $-3$}", lambda v: -3 * v), ("{divide by $-2$}", lambda v: Fraction(v, -2))]


def tikz() -> str:
    rows = [["{move}", "{left}", "{sign}", "{right}"], ["{start}", num(A), "<", num(B)]]
    shade = set()
    for i, (name, f) in enumerate(MOVES):
        a, b = f(A), f(B)
        s = "<" if a < b else ">"
        rows.append([name, num(a), s, num(b)])
        if s == ">":
            shade |= {(i + 2, j) for j in range(1, 4)}
    turned = [r[0] for r in rows[2:] if r[2] == ">"]
    assert turned == [m for m, _ in MOVES if "-" in m]
    return table(0, 0, rows, [3.2, 1.2, 0.9, 1.2], shade=shade)
