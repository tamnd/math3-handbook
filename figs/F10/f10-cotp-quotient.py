"""F10, Chapter 9, fig:cotp-quotient. The truth values of a complete Boolean algebra and the two classes of an
ultrafilter.

The Boolean algebra is the power set of {1, 2, 3}, drawn as a cube with the empty set at the bottom. The ultrafilter F
is the set of the subsets that contain 1. Two truth values A and A' fall in one class when A meet U = A' meet U for
some U in F. The program checks that F is an ultrafilter (it is closed upward and under meets, it does not contain the
empty set, and it holds exactly one of A and its complement), computes the classes, and checks that there are two of
them: F itself, the class of the top, and its complement, the class of the bottom.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

BASE = (1, 2, 3)
ELTS = [frozenset(s) for r in range(4) for s in combinations(BASE, r)]
TOP = frozenset(BASE)
F = [a for a in ELTS if 1 in a]

assert frozenset() not in F and TOP in F
assert all(b in F for a in F for b in ELTS if a <= b)
assert all((a & b) in F for a in F for b in F)
assert all((a in F) != ((TOP - a) in F) for a in ELTS)


def same(a, b):
    return any((a & u) == (b & u) for u in F)


CLASSES = []
for a in ELTS:
    for cl in CLASSES:
        if same(a, cl[0]):
            cl.append(a)
            break
    else:
        CLASSES.append([a])
assert len(CLASSES) == 2
assert {frozenset(cl) for cl in CLASSES} == {frozenset(F), frozenset(a for a in ELTS if a not in F)}

POS = {frozenset(): (2.0, 0.0), frozenset({1}): (0.6, 1.0), frozenset({2}): (2.0, 1.0), frozenset({3}): (3.4, 1.0),
       frozenset({1, 2}): (0.6, 2.0), frozenset({1, 3}): (2.0, 2.0), frozenset({2, 3}): (3.4, 2.0), TOP: (2.0, 3.0)}
EDGES = [(a, b) for a in ELTS for b in ELTS if a < b and len(b) == len(a) + 1]
assert len(EDGES) == 12


def tex(a):
    return "\\varnothing" if not a else "\\{" + ",".join(str(x) for x in sorted(a)) + "\\}"


ALT = ("The eight subsets of the set 1, 2, 3 as a cube, with the empty set at the bottom and the whole set at the top, "
       "joined by the twelve edges of inclusion. The four subsets that contain 1 are filled dots in colour and form the "
       "ultrafilter F, the class of the top. The other four are hollow grey dots, the class of the bottom.")


@figure("f10-cotp-quotient", size=(FULL * 0.6, 2.0), aspect="auto", alt=ALT)
def quotient(c):
    c.view(-0.6, 5.6, -0.4, 3.4)
    for a, b in EDGES:
        c.segment(POS[a], POS[b], color="light", width=0.8)
    for a in ELTS:
        inF = a in F
        c.point(POS[a], color="accent" if inF else "muted", hollow=not inF, r=2.4)
        side = "left" if POS[a][0] < 1.5 else "right"
        c.label(POS[a], tex(a), pos=side, size="scriptsize", gap=4.0, color="ink" if inF else "muted")
    c.text((4.3, 2.9), "class of 1: F", pos="right", size="scriptsize", color="accent")
    c.text((4.3, 0.1), "class of 0", pos="right", size="scriptsize", color="muted")
