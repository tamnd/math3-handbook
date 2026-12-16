"""A4, Chapter 2, fig:rquo-cosets-z. The five cosets of 5Z on the number line.

The top line shows the integers from -7 to 12, each coloured by its remainder on division by 5. Below it, one line for
each coset r + 5Z holds only the points of that coset. The program checks that the five rows cover the top line once.
"""

from mhb.figlib import FULL, figure

LO, HI = -7, 12
COLOR = ["ink", "series1", "series2", "series3", "series5"]
ROWS = [[n for n in range(LO, HI + 1) if n % 5 == r] for r in range(5)]
assert sorted(n for row in ROWS for n in row) == list(range(LO, HI + 1))

ALT = ("Six number lines from minus 7 to 12. On the top line every integer is a dot, coloured by its remainder modulo "
       "5 in five colours that repeat with period 5. Each of the five lines below shows one colour: the multiples of 5, "
       "then the integers of remainder 1, 2, 3 and 4, labelled 0 + 5Z to 4 + 5Z on the left.")

NAMES = ["0+5\\mathbb{Z}", "1+5\\mathbb{Z}", "2+5\\mathbb{Z}", "3+5\\mathbb{Z}", "4+5\\mathbb{Z}"]


@figure("a4-rquo-cosets-z", size=(FULL, 2.6), alt=ALT)
def cosets(c):
    s = 0.62  # the gap between two integers
    top = 5.6
    c.segment((s * (LO - 0.6), top), (s * (HI + 0.6), top), color="ink", width=0.6)
    for n in range(LO, HI + 1):
        c.point((s * n, top), color=COLOR[n % 5], r=2.4)
        c.label((s * n, top), str(n), pos="above", size="scriptsize", gap=4)
    c.label((s * (LO - 0.9), top), r"\mathbb{Z}", pos="left", size="footnotesize")
    for r, row in enumerate(ROWS):
        y = 4.3 - r
        c.segment((s * (LO - 0.6), y), (s * (HI + 0.6), y), color="light", width=0.5)
        for n in row:
            c.segment((s * n, top - 0.12), (s * n, y + 0.12), color="light", width=0.4, dash="dotted")
            c.point((s * n, y), color=COLOR[r], r=2.4)
        c.label((s * (LO - 0.9), y), NAMES[r], pos="left", size="footnotesize")
