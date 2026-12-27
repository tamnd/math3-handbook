"""F8, Chapter 10, fig:morr-tree. The binary tree of formulas under a formula of rank infinity, three levels deep.

The program builds the strings of length at most 3 and models phi_s by the interval of the numbers in [0, 1) whose
binary digits begin with s. It checks that each set is the disjoint union of the two sets below it, and that the
marked strings are the beginnings of one string.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure

DEPTH = 3
NODES = ["".join(t) for n in range(DEPTH + 1) for t in product("01", repeat=n)]
assert len(NODES) == 15


def interval(s):
    a = sum((Fraction(int(d), 2 ** (i + 1)) for i, d in enumerate(s)), Fraction(0))
    return a, a + Fraction(1, 2 ** len(s))


for s in NODES:
    a, b = interval(s)
    (a0, b0), (a1, b1) = interval(s + "0"), interval(s + "1")
    assert a0 == a and b0 == a1 and b1 == b and a0 < b0 < b1

PATH = ["", "0", "01", "011"]
assert all(PATH[-1].startswith(s) and len(s) == k for k, s in enumerate(PATH))

ALT = ("A binary tree with the formula phi at the root, two formulas below it, then four, then eight, each named by a "
       "string of the digits 0 and 1. Dots below the last row show that it goes on. The path 0, 1, 1 from the root is "
       "marked in color.")


@figure("f8-morr-tree", size=(FULL * 0.85, 2.35), alt=ALT)
def tree(c):
    def at(s):
        a, b = interval(s)
        return (float(a + b) / 2 * 8.4, -len(s) * 0.95)

    for s in NODES:
        if len(s) < DEPTH:
            for d in "01":
                on = s in PATH and s + d in PATH
                (x0, y0), (x1, y1) = at(s), at(s + d)
                c.segment((x0, y0 - 0.24), (x1, y1 + 0.24), color="accent" if on else "muted",
                          width=1.6 if on else 0.7)
    for s in NODES:
        c.label(at(s), r"\varphi_{%s}" % s if s else r"\varphi", pos="center", size="small",
                color="accent" if s in PATH else "ink")
        if len(s) == DEPTH:
            x, y = at(s)
            c.label((x, y - 0.42), r"\vdots", pos="center", size="scriptsize",
                    color="accent" if s in PATH else "muted")
