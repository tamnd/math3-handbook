"""F14, Chapter 5, fig:brcr-double-swap. A crossing, the inverse crossing and the double crossing.

The program checks which strand lies in front, and that the double crossing is a braid with the trivial permutation that
acts on the free group, so it is not trivial.
"""

from mhb.figlib import FULL, figure

from _braids14 import artin, braid, run

assert run([1], 2)[1] == [(1, 2)] and run([-1], 2)[1] == [(2, 1)]
assert run([1, 1], 2)[0][-1] == [1, 2] and run([1, 1], 2)[1] == [(1, 2), (2, 1)]
assert artin([1, 1], 2) != [[1], [2]] and artin([1, -1], 2) == [[1], [2]]

ALT = ("Three braids with two strands, read from top to bottom. Left: the strand A goes from the upper left to the lower "
       "right and passes in front of B. Middle: A goes from the upper left to the lower right behind B. Right: A "
       "passes in front of B, and then B passes in front of A. Both strands end below the place where they start.")


@figure("f14-brcr-double-swap", size=(FULL, 1.95), alt=ALT)
def double_swap(a):
    two = ("accent", "ink")
    for x, word, dy, low, tex in ((0.0, [1], 2.0, ("B", "A"), r"\sigma_{A, B}"),
                                  (3.0, [-1], 2.0, ("B", "A"), r"\sigma_{B, A}^{-1}"),
                                  (6.0, [1, 1], 1.0, ("A", "B"), r"\sigma_{B, A} \circ \sigma_{A, B}")):
        end = braid(a, word, 2, x0=x, dx=1.1, dy=dy, colors=two, above=("A", "B"), below=low)
        a.label((x + 0.55, end - 0.68), tex, pos="center", size="small")
