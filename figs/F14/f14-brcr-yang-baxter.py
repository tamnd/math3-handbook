"""F14, Chapter 5, fig:brcr-yang-baxter. The two sides of the Yang-Baxter equation.

The program checks the order of the crossings, that A lies in front of B and C and B in front of C, and that both braids
act in the same way on the free group.
"""

from mhb.figlib import FULL, figure

from _braids14 import artin, braid, run

assert run([1, 2, 1], 3)[1] == [(1, 2), (1, 3), (2, 3)] and run([2, 1, 2], 3)[1] == [(2, 3), (1, 3), (1, 2)]
assert artin([1, 2, 1], 3) == artin([2, 1, 2], 3)

ALT = ("An equation between two braids with the strands A, B and C, read from top to bottom. Left: A crosses in front of "
       "B, then A in front of C, then B in front of C. Right: B crosses in front of C, then A in front of C, then A in "
       "front of B. Below, the order is C, B, A in both pictures.")


@figure("f14-brcr-yang-baxter", size=(FULL, 2.2), alt=ALT)
def yang_baxter(a):
    for x, word in ((0.0, [1, 2, 1]), (4.4, [2, 1, 2])):
        end = braid(a, word, 3, x0=x, dx=1.1, dy=0.95, colors=("accent", "ink", "muted"), above=("A", "B", "C"),
                    below=("C", "B", "A"))
    a.label((3.3, end / 2), "=", pos="center")
