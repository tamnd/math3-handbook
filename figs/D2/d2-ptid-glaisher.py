"""D2, Chapter 5, fig:ptid-glaisher. Glaisher's map on 5 + 5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1, a partition of 25.

Equal parts are merged in groups whose sizes are the powers of 2 in the binary form of their number: 2 = 2 copies
of 5, 3 = 2 + 1 copies of 3, 6 = 4 + 2 copies of 1. The method: the program computes the image 10 + 6 + 4 + 3 + 2,
checks that its parts are distinct with the sum 25, and draws each part of the image as the pieces it came from,
coloured by the odd part.
"""

from mhb.figlib import FULL, figure, style, tint

LAM = [5, 5, 3, 3, 3, 1, 1, 1, 1, 1, 1]
COL = {5: "series1", 3: "series2", 1: "series3"}


def glaisher(lam):
    out = []
    for a in sorted(set(lam), reverse=True):
        c, b = lam.count(a), a
        while c:
            if c % 2:
                out.append((b, a))
            c, b = c // 2, 2 * b
    return sorted(out, reverse=True)


IMG = glaisher(LAM)
assert [b for b, _ in IMG] == [10, 6, 4, 3, 2] and sum(b for b, _ in IMG) == sum(LAM) == 25

ALT = ("Left: a Ferrers diagram with rows of 5, 5, 3, 3, 3 and six rows of 1, in three colours by the size of the part. "
       "Right: rows of 10, 6, 4, 3 and 2 squares. The row of 10 is two pieces of 5, the row of 6 two pieces of 3, the "
       "row of 4 four pieces of 1, the row of 3 one piece of 3, and the row of 2 two pieces of 1. An arrow points "
       "from left to right.")


def row(c, x, y, a, fill, pieces):
    for j in range(a):
        c.polygon([(x + j, y), (x + j + 1, y), (x + j + 1, y - 1), (x + j, y - 1)], fill=fill, color="light",
                  width=style.CTRL)
    for t in range(0, a + 1, pieces):
        c.segment((x + t, y), (x + t, y - 1), color="ink", width=style.VECTOR)
    c.segment((x, y), (x + a, y), color="ink", width=style.VECTOR)
    c.segment((x, y - 1), (x + a, y - 1), color="ink", width=style.VECTOR)


@figure("d2-ptid-glaisher", size=(FULL, 2.4), alt=ALT)
def glaisher_fig(c):
    for i, a in enumerate(LAM):
        row(c, 0, -i, a, tint(COL[a], 0.5), a)
    c.label((2.5, 0.6), r"5 + 5 + 3 + 3 + 3 + 1^6", pos="center", size="footnotesize")
    c.arrow((7, -3), (10, -3), color="ink")
    for i, (b, a) in enumerate(IMG):
        row(c, 11, -i * 1.6, b, tint(COL[a], 0.5), a)
        c.label((11 + b, -i * 1.6 - 0.5), rf"{b} = {b // a} \cdot {a}", pos="right", size="footnotesize")
    c.label((16, 0.6), r"10 + 6 + 4 + 3 + 2", pos="center", size="footnotesize")
