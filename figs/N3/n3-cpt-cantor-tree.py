"""N3, Chapter 4, fig:cpt-cantor-tree.

The binary tree of ternary addresses. Each interval of C_n is the set of the points of [0, 1] whose first n ternary
digits are a given word in the digits 0 and 2. Going down the tree adds one digit: the left child of an interval
takes the digit 0 and keeps its left third, the right child takes 2 and keeps its right third. A point of the Cantor
set is a path down the tree, an infinite word in 0 and 2.

The method: exact fractions. The interval with the word a_1 ... a_n is [s, s + 3^(-n)] with s = sum a_k 3^(-k); the
program checks that the children lie inside their parent.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

DEPTH = 3


def interval(word):
    s = sum(Fraction(int(a), 3 ** (k + 1)) for k, a in enumerate(word))
    return s, s + Fraction(1, 3 ** len(word))


WORDS = [[""]]
for n in range(DEPTH):
    WORDS.append([w + d for w in WORDS[-1] for d in "02"])
for n in range(DEPTH):
    for w in WORDS[n]:
        a, b = interval(w)
        for d in "02":
            x, y = interval(w + d)
            assert a <= x and y <= b
ALT = ("A tree drawn over the stages of the Cantor set. At the top is the interval from 0 to 1. Two branches lead "
       "down to its left third, marked 0, and its right third, marked 2. Each of these splits again in the same way, "
       "for three levels, ending in eight short intervals. A path of branches down the tree spells the ternary "
       "digits of a point.")


@figure("n3-cpt-cantor-tree", size=(FULL, 2.0), alt=ALT)
def tree(c):
    c.view(-0.08, 1.08, -0.98, 0.08)
    gap = 0.3
    for n in range(DEPTH + 1):
        y = -gap * n
        for w in WORDS[n]:
            a, b = interval(w)
            c.segment((float(a), y), (float(b), y), color="accent", width=2.4)
            if n < DEPTH:
                for d in "02":
                    x0, x1 = interval(w + d)
                    m0 = float(a + b) / 2
                    m1 = float(x0 + x1) / 2
                    c.segment((m0, y - 0.02), (m1, y - gap + 0.025), color="muted", width=0.5)
                    if n < 2:
                        c.label(((m0 + m1) / 2, y - gap / 2), d, pos="left" if d == "0" else "right",
                                size="scriptsize")
        if n == DEPTH:
            for w in WORDS[n]:
                a, b = interval(w)
                c.label((float(a + b) / 2, y), w, pos="below", size="tiny", math=False, gap=3)
