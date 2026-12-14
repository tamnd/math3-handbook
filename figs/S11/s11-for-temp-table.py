"""S11, Chapter 11, fig:for-temp-table. The table of values of F = 1.8 C + 32 and of the rough rule 2C + 30,
computed with exact fractions. The program checks that the two rows agree only at C = 10 (framed), that 37 C is
98.6 F and that -40 C is -40 F."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction

CS = [-40, -10, 0, 10, 20, 30, 37, 100]


def exact(c):
    v = Fraction(9, 5) * c + 32
    return int(v) if v.denominator == 1 else float(v)


def tikz() -> str:
    code, vals = value_table([("1.8C + 32", exact), ("2C + 30", lambda c: 2 * c + 30)], CS, letter="C",
                             colw=0.95, first=2.1, mark_equal=True)
    assert [c for c, a, b in zip(CS, vals[0], vals[1]) if a == b] == [10]
    assert vals[0][CS.index(37)] == 98.6 and vals[0][0] == -40
    return code
