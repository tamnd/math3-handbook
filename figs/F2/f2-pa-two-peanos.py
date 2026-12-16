"""F2, Chapter 10, fig:pa-two-peanos. Left: in a Peano system, a set that contains the start and is closed under the
successor is everything. Right: in a nonstandard model M, the set A of values of numerals contains 0 and is closed
under S but misses the block of c.

The program checks that the region A on the right contains the standard points and none of the points of the block.
"""

from mhb.figlib import FULL, figure

H_IN = 1.45
STD = [0.6 + 0.75 * k for k in range(4)]
BLOCK = [4.6, 5.3, 6.0]
A_RIGHT = (0.3, 3.75)
assert all(A_RIGHT[0] < x < A_RIGHT[1] for x in STD) and all(not A_RIGHT[0] < x < A_RIGHT[1] for x in BLOCK)

ALT = ("Two panels. Left, titled Peano system: points 0, 1, 2, 3 joined by successor arrows and followed by dots, "
       "all inside one shaded box labelled A equals P. Right, titled nonstandard model M: points 0, 1, 2, 3 with "
       "arrows inside a dashed accent box labelled A, and further right outside the box the points c minus 1, c, "
       "c plus 1 of a nonstandard block. A note says that A contains 0 and is closed under S, but A is not M.")


@figure("f2-pa-two-peanos", size=(FULL, H_IN), alt=ALT)
def two_peanos(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 1.6
    # left panel
    c.text((2.0, H - 0.2), "Peano system", pos="below", size="footnotesize")
    c.region([(0.15, y - 0.55), (4.6, y - 0.55), (4.6, y + 0.45), (0.15, y + 0.45)], color="accent", k=0.88)
    for i, x in enumerate(STD):
        c.point((x, y), label=rf"{i}", pos="below", size="footnotesize")
        c.arrow((x + 0.12, y + 0.05), (x + 0.63, y + 0.05), color="muted", width=0.5)
    c.label((3.95, y), r"\cdots", pos="center", size="footnotesize")
    c.label((2.4, y - 0.55), r"A = P", pos="below", size="footnotesize", color="accent")
    # right panel
    x0 = 6.6
    c.text((x0 + 3.2, H - 0.2), "nonstandard model M", pos="below", size="footnotesize")
    c.rounded_rect(x0 + A_RIGHT[0], y - 0.5, x0 + A_RIGHT[1], y + 0.4, 0.2, color="accent", dash="dashed",
                   width=0.6)
    for i, x in enumerate(STD):
        c.point((x0 + x, y), label=rf"{i}", pos="below", size="footnotesize")
        if i < 3:
            c.arrow((x0 + x + 0.12, y + 0.05), (x0 + x + 0.63, y + 0.05), color="muted", width=0.5)
    c.label((x0 + 3.35, y), r"\cdots", pos="center", size="footnotesize")
    for x, lab in zip(BLOCK, [r"c-1", r"c", r"c+1"]):
        c.point((x0 + x, y), label=lab, pos="below", size="footnotesize")
    c.label((x0 + 4.1, y), r"\cdots", pos="center", size="footnotesize")
    c.label((x0 + 6.45, y), r"\cdots", pos="center", size="footnotesize")
    c.label((x0 + 2.0, y - 0.5), r"A", pos="below", size="footnotesize", color="accent")
    c.label((x0 + 3.2, 0.25), r"0 \in A,\ A \text{ closed under } S,\ A \neq M", size="footnotesize",
            pos="center")
