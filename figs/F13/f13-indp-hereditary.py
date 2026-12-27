"""F13, Chapter 6, fig:indp-hereditary. The number 100 in hereditary base 2 as a tree, twice: with numbers and with ordinals.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13indp", pathlib.Path(__file__).with_name("f13-indp-opening.py"))
G = importlib.util.module_from_spec(_s)
_s.loader.exec_module(G)
T = G.T

A = G.code(2, 100)
assert G.value(2, A) == 100 and [G.value(2, e) for e in A] == [6, 5, 2]
assert T.tex(A) == r"\omega^{\omega^{\omega} + \omega} + \omega^{\omega^{\omega} + 1} + \omega^{\omega}"


def at(a, path):
    for i in path:
        a = a[i]
    return a


HI = 2.3
ALT = ("The same tree twice, with the root at the bottom. The root has three children. The first child has two children: over the "
       "first of them stand two more nodes in a line, over the second one node. The second child has two children, one with two "
       "more nodes in a line and one leaf. The third child has one child with one leaf. In the tree on the left the root has the "
       "number 100, its children have the numbers 6, 5 and 2, and all leaves have 0. In the tree on the right the numbers are "
       "replaced by ordinals: the children of the root have omega to the omega + omega, omega to the omega + 1, and omega.")


@figure("f13-indp-hereditary", size=(FULL, HI), alt=ALT)
def hereditary(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dy = 1.02
    for x, dx, lab in ((0.25, 1.0, lambda a: str(G.value(2, a))), (6.15, 1.33, T.tex)):
        P = T.draw(c, A, x, 0.75, dx, dy)
        for p, (u, v) in P.items():
            if p == (0,):
                c.label((u - 0.06, v - 0.24), lab(at(A, p)), pos="left", size="footnotesize", gap=0)
            elif p:
                c.label((u + 0.1, v + 0.02), lab(at(A, p)), pos="right", size="footnotesize", gap=0)
            else:
                c.label((u, v - 0.4), lab(A), pos="center", size="small")
