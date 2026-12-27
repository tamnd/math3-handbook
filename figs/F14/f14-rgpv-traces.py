"""F14, Chapter 6, fig:rgpv-traces. The right and the left trace of an endomorphism.

The program checks the two values on graded spaces with a character d: the turn with a mark has the factor d(g) on the
right and 1/d(g) on the left. For the group Z/3 over the field with 7 elements the line of degree 1 has the dimensions
2 and 4, the numbers of the text.
"""

from mhb.figlib import FULL, figure

from _rigid14 import loop
from _strings14 import box

P, ZETA = 7, 2
assert pow(ZETA, 3, P) == 1 and ZETA != 1
right = [pow(ZETA, k, P) for k in range(3)]
left = [pow(x, -1, P) for x in right]
assert (right[1], left[1]) == (2, 4) and right[1] * left[1] % P == 1
assert sum(right) % P == 0 and sum(left) % P == 0      # the answer to the first check

ALT = ("Two closed strands, each with a box f. Left: the box is on the left side of the loop, where the strand goes down "
       "with the name X. The strand returns on the right side as X star. The turn at the bottom is marked with ev with "
       "a tilde. Right: the box is on the right side of the loop, and the strand returns on the left side as X star. The "
       "turn at the top is marked with coev with a tilde.")


@figure("f14-rgpv-traces", size=(0.8 * FULL, 1.9), alt=ALT)
def traces(a):
    loop(a, 0.0, 1.5, 0.0, 1.5, 0.65, bottom="accent")
    box(a, (0.0, 0.75), "f")
    a.label((0.0, 1.4), "X", pos="left", size="small")
    a.label((1.5, 0.75), "X^*", pos="right", size="small")
    a.label((0.75, -0.65), r"\widetilde{\operatorname{ev}}_X", pos="below", size="small", color="accent")
    a.label((0.75, 2.15), r"\operatorname{coev}_X", pos="above", size="small")
    loop(a, 4.0, 5.5, 0.0, 1.5, 0.65, top="accent")
    box(a, (5.5, 0.75), "f")
    a.label((5.5, 1.4), "X", pos="right", size="small")
    a.label((4.0, 0.75), "X^*", pos="left", size="small")
    a.label((4.75, -0.65), r"\operatorname{ev}_X", pos="below", size="small")
    a.label((4.75, 2.15), r"\widetilde{\operatorname{coev}}_X", pos="above", size="small", color="accent")
