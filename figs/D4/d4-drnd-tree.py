"""D4, Chapter 11, fig:drnd-tree. The tree of partial assignments and the path of the method.

The formula has the clauses x1 or x2 or x3, not x1 or x2, not x2 or not x3, and not x1 or x3, and X is the number
of satisfied clauses under a uniform random assignment. Each node of the tree is a partial assignment of x1, x2, x3
in this order; the left child sets the next variable to 1 and the right child sets it to 0. The program computes the
conditional mean of X at each node by averaging over all completions, and follows the method: it goes to the child
with the larger mean, with a tie to the value 1, as MaxSat in examples/D4/derandom does. It checks the root mean 25/8,
the path x1 = 0, x2 = 1, x3 = 0 with the means 7/2, 7/2 and 4, and that the end satisfies all 4 clauses.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure

CLAUSES = [[1, 2, 3], [-1, 2], [-2, -3], [-1, 3]]


def sat(x):
    return sum(1 for c in CLAUSES if any((x[abs(l) - 1] == 1) == (l > 0) for l in c))


def mean(prefix):
    rest = list(product((1, 0), repeat=3 - len(prefix)))
    return Fraction(sum(sat(tuple(prefix) + r) for r in rest), len(rest))


PATH = ()
while len(PATH) < 3:
    PATH = PATH + ((1,) if mean(PATH + (1,)) >= mean(PATH + (0,)) else (0,))

assert mean(()) == Fraction(25, 8)
assert PATH == (0, 1, 0)
assert [mean(PATH[:j]) for j in range(1, 4)] == [Fraction(7, 2), Fraction(7, 2), 4]
assert sat(PATH) == len(CLAUSES) == 4
assert [mean(p) for p in ((1,), (0,), (1, 1), (1, 0), (0, 1), (0, 0))] == [Fraction(11, 4), Fraction(7, 2), 3,
                                                                           Fraction(5, 2), Fraction(7, 2),
                                                                           Fraction(7, 2)]
assert [sat(p) for p in product((1, 0), repeat=3)] == [3, 3, 3, 2, 3, 4, 4, 3]

ALT = ("A binary tree of depth 3 with 15 nodes. Each node shows a fraction: 25/8 at the root, 11/4 and 7/2 below it, "
       "then 3, 5/2, 7/2 and 7/2, and the leaves 3, 3, 3, 2, 3, 4, 4, 3. Each edge carries the value 1 or 0 of the "
       "next variable, 1 to the left. A thick path goes right, left and right, through 7/2, 7/2 and 4.")


def xy(prefix):
    d = len(prefix)
    k = sum((1 - b) << (d - 1 - i) for i, b in enumerate(prefix))
    w = 8 / 2 ** d
    return (k * w + w / 2, 3 - d)


def tex(q):
    q = Fraction(q)
    return str(q.numerator) if q.denominator == 1 else rf"\tfrac{{{q.numerator}}}{{{q.denominator}}}"


@figure("d4-drnd-tree", size=(FULL, 2.2), aspect="auto", alt=ALT)
def tree(c):
    nodes = [p for d in range(4) for p in product((1, 0), repeat=d)]
    for p in nodes:
        if len(p) < 3:
            for b in (1, 0):
                q = p + (b,)
                on = PATH[:len(q)] == q
                c.segment(xy(p), xy(q), color="accent" if on else "muted", width=1.6 if on else 0.6)
                m = ((xy(p)[0] + xy(q)[0]) / 2, (xy(p)[1] + xy(q)[1]) / 2)
                c.label(m, str(b), pos="above left" if b == 1 else "above right", size="scriptsize",
                        color="muted")
    for p in nodes:
        on = PATH[:len(p)] == p
        c.point(xy(p), color="accent" if on else "ink", r=1.8)
        c.label(xy(p), tex(mean(p)), pos="below" if len(p) == 3 else "above" if not p else "left" if p[-1:] == (1,) else "right",
                size="footnotesize", halo=True)
    for d in range(3):
        c.label((-0.3, 2.5 - d), rf"x_{d + 1}", pos="left", size="footnotesize")
