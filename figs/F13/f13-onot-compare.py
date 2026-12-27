"""F13, Chapter 3, fig:onot-compare. Two codes as trees. The program finds the first place where they differ and marks the
vertex that decides.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

nat, OMEGA = T.nat, T.OMEGA
BIG = (nat(2), ())
A = (BIG, nat(3))
B = (BIG,) + (nat(2),) * 5
assert T.is_code(A) and T.is_code(B) and B < A
assert T.tex(A) == r"\omega^{\omega^{2} + 1} + \omega^{3}" and T.tex(B) == r"\omega^{\omega^{2} + 1} + \omega^{2} \cdot 5"


def decide(a, b, at=()):
    """The path to the first vertex that one of the trees has and the other has not, and the tree that has it (0 or 1)."""
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return decide(x, y, at + (i,))
    return at + (min(len(a), len(b)),), int(len(a) < len(b))


MARK, SIDE = decide(A, B)
assert (MARK, SIDE) == ((1, 2), 0)      # the third 1 of the exponent 3

HI = 1.95
ALT = ("Two trees with the root at the bottom. Left: the tree of omega to the power (omega squared + 1), "
       "plus omega cubed. Its second branch is a vertex with three leaves, and the third leaf has a ring and"
       " the words: no partner. Right: the tree of omega to the power (omega squared + 1), plus (omega "
       "squared) times 5. Its first branch is the same as on the left, and each of the five other branches "
       "is a vertex with two leaves. A sign between the codes says that the left one is larger.")


@figure("f13-onot-compare", size=(FULL, HI), alt=ALT)
def compare(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dx, dy = 0.54, 0.9
    xb = W - 0.1 - T.leaves(B) * dx
    P = T.draw(c, A, 0.3, 0.95, dx, dy)
    Q = T.draw(c, B, xb, 0.95, dx, dy)
    x, y = P[MARK]
    c.circle((x, y), 0.17, color="accent", width=1.0)
    c.text((x + 0.2, y + 0.42), "no partner", size="footnotesize", color="accent")
    c.label((P[()][0], 0.35), T.tex(A), pos="center", size="small")
    c.label((Q[()][0], 0.35), T.tex(B), pos="center", size="small")
    c.label(((P[()][0] + Q[()][0]) / 2 - 0.1, 0.35), ">", pos="center", size="small")
