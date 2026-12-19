"""T4, Chapter 3, fig:tors-mazur.

The fifteen groups of Mazur's theorem, each as a bar whose height is its order: the cyclic groups Z/nZ for
n = 1, ..., 10 and 12, and the groups Z/2Z x Z/2nZ for n = 1, ..., 4, of orders 4, 8, 12 and 16. The cyclic group of
order 11 is missing, and no group has more than 16 elements.

The method: the program lists the groups and their orders and checks that there are fifteen, with largest order 16.
"""

from mhb.figlib import FULL, figure

CYC = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]
PROD = [2, 4, 6, 8]
assert len(CYC) + len(PROD) == 15 and 11 not in CYC and max(2 * m for m in PROD) == 16

ALT = ("A bar chart with fifteen bars. The first eleven, in one colour, are labelled 1 to 10 and 12 and have those "
       "heights; a gap marks the missing 11. The last four, in a second colour, are labelled 2 x 2, 2 x 4, 2 x 6 and "
       "2 x 8 and have heights 4, 8, 12 and 16.")


@figure("t4-tors-mazur", size=(FULL, 2.4), aspect="auto", alt=ALT)
def mazur(c):
    c.view(-1.2, 17.6, -2.6, 18.5)
    c.axes(0, 17.0, 0, 16.5, xlabel="", ylabel=r"\text{order}", xticks=(), yticks=(4, 8, 12, 16), over=0.4, zero="")
    pos = 0.6
    for n in range(1, 13):
        if n in CYC:
            c.polygon([(pos, 0), (pos + 0.6, 0), (pos + 0.6, n), (pos, n)], fill="series1", color="series1",
                      width=0.4)
            c.label((pos + 0.3, 0), str(n), pos="below", size="footnotesize")
        else:
            c.label((pos + 0.3, 0.3), "-", pos="above", size="footnotesize", color="muted")
        pos += 1.0
    pos += 0.4
    for m in PROD:
        c.polygon([(pos, 0), (pos + 0.6, 0), (pos + 0.6, 2 * m), (pos, 2 * m)], fill="series2", color="series2",
                  width=0.4)
        c.label((pos + 0.3, 0), rf"2{{\times}}{m}", pos="below", size="footnotesize")
        pos += 1.0
