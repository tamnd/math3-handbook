"""G1, Chapter 9, fig:tych-cantor-cube. The Cantor cube {0,1}^N and the Cantor set.

The binary tree of the words of length at most 4 is drawn so that the node of a word w sits above the middle of the
interval I_w of the Cantor set construction: I_empty = [0,1], and the digit 0 or 1 keeps the left or right third.
Under the tree are the 16 intervals of the fourth step. The path of the word 0110 and its interval are in the accent
colour. The program computes the intervals with exact fractions, checks that each lies in its parent with a third of
its length, and that I_0110 = [24/81, 25/81], the interval of the points h(a) with a starting with 0, 1, 1, 0.
"""

from fractions import Fraction as Fr
from itertools import product

from mhb.figlib import FULL, figure

DEPTH = 4
WORD = (0, 1, 1, 0)


def interval(w):
    lo, ln = Fr(0), Fr(1)
    for d in w:
        ln /= 3
        lo += 2 * d * ln
    return lo, lo + ln


WORDS = [w for n in range(DEPTH + 1) for w in product((0, 1), repeat=n)]
for w in WORDS:
    if w:
        lo, hi = interval(w)
        plo, phi = interval(w[:-1])
        assert plo <= lo and hi <= phi and hi - lo == (phi - plo) / 3
assert interval(WORD) == (Fr(24, 81), Fr(25, 81))
lo, hi = interval(WORD)
assert lo == sum(Fr(2 * a, 3 ** (k + 1)) for k, a in enumerate(WORD))
ALT = ("A binary tree with four levels below its root, its nodes spread so that each sits above a piece of the "
       "Cantor set. Below the tree, a row of sixteen short intervals, the fourth step of the Cantor set. The path "
       "left, right, right, left from the root is coloured, and it ends above the coloured interval from 24 over 81 "
       "to 25 over 81.")


def node(w):
    lo, hi = interval(w)
    return (float(lo + hi) / 2, 4.0 - len(w))


@figure("g1-tych-cantor-cube", size=(FULL * 0.9, 2.4), aspect="auto", alt=ALT)
def cantor(c):
    c.view(-0.05, 1.05, -0.9, 4.3)
    hot = {WORD[:n] for n in range(DEPTH + 1)}
    for w in WORDS:
        if w:
            on = w in hot and w[:-1] in hot
            c.segment(node(w[:-1]), node(w), color="accent" if on else "muted", width=1.0 if on else 0.4)
    for w in WORDS:
        c.point(node(w), r=1.1 if w in hot else 0.8, color="accent" if w in hot else "ink")
    for d, w in ((0, (0,)), (1, (1,))):
        c.label(node(w), str(d), pos="above left" if d == 0 else "above right", size="scriptsize", gap=2)
    c.segment((0, -0.55), (1, -0.55), color="light", width=0.5)
    for w in product((0, 1), repeat=DEPTH):
        a, b = interval(w)
        c.segment((float(a), -0.55), (float(b), -0.55), color="accent" if w == WORD else "ink", width=2.2)
    c.label((0, -0.55), "0", pos="below", size="scriptsize", gap=3)
    c.label((1, -0.55), "1", pos="below", size="scriptsize", gap=3)
    c.label((float(lo + hi) / 2, -0.55), r"\tfrac{24}{81}", pos="below", size="scriptsize", gap=3)
    c.segment(node(WORD), (float(lo + hi) / 2, -0.45), color="accent", width=0.5, dash="dashed")
