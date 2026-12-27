"""F14, Chapter 6, fig:rgpv-trace-tensor. The trace of f ⊗ g in three pictures.

The program checks tr(f ⊗ g) = tr(f) tr(g) for two integer matrices, with the order of the turns in the picture: the
loop of g is closed first.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _rigid14 import loop
from _strings14 import box

F, G = np.array([[1, 2], [3, 4]]), np.array([[2, 0, 1], [1, 1, 0], [0, 5, 3]])
FG = np.einsum("ab,cd->acbd", F, G)
INNER = np.einsum("acbc->ab", FG)                      # close the loop of g
assert (INNER == F * np.trace(G)).all()
assert np.trace(INNER) == np.trace(F) * np.trace(G) == 30

ALT = ("An equation of three pictures. In the first one two closed strands are nested. The outer one has a box f and the "
       "inner one a box g, both on their left sides. In the second picture only the loop with the box f is left, and a "
       "small box with the trace of g stands inside it. In the third picture this small box stands on the right of the "
       "loop.")


@figure("f14-rgpv-trace-tensor", size=(FULL, 1.9), alt=ALT)
def trace_tensor(a):
    def scalar(x):
        a.rounded_rect(x - 0.5, 0.5, x + 0.5, 1.0, 0.24, fill="white", color="accent", width=0.8)
        a.label((x, 0.75), r"\operatorname{tr}(g)", pos="center", size="small")

    loop(a, 0.0, 2.7, 0.2, 1.3, 1.05)
    loop(a, 0.9, 1.8, 0.2, 1.3, 0.45)
    box(a, (0.0, 0.75), "f")
    box(a, (0.9, 0.75), "g")
    a.label((3.6, 0.75), "=", pos="center", size="small")
    loop(a, 4.7, 7.0, 0.2, 1.3, 1.05)
    box(a, (4.7, 0.75), "f")
    scalar(5.95)
    a.label((7.8, 0.75), "=", pos="center", size="small")
    loop(a, 8.9, 10.4, 0.2, 1.3, 1.05)
    box(a, (8.9, 0.75), "f")
    scalar(11.5)
