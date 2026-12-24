"""N20, Chapter 12, fig:scon-singular. The bound n - 8 for the dimension of the singular set and the dimension n - 1 of the boundary.

The program checks that the difference is 7 for every n from 8 to 13.
"""

from mhb.figlib import FULL, figure

LAST = 13
assert all((n - 1) - (n - 8) == 7 for n in range(8, LAST + 1))
ALT = ("The horizontal axis is the dimension n from 2 to 13. Hollow dots at the heights n minus 1 rise from 1 to 12. Filled dots at the "
       "heights n minus 8 start at n = 8 with the height 0 and rise to 5. A double arrow at n = 11 between the two rows has the number 7. "
       "The part of the plane for n up to 7 is shaded and says that the singular set is empty.")


@figure("n20-scon-singular", size=(FULL * 0.8, 2.6), aspect="auto", alt=ALT)
def draw(a):
    a.region([(1.5, 0), (7.5, 0), (7.5, 12.5), (1.5, 12.5)], color="muted", k=0.88)
    a.axes(1.5, LAST, 0, 12, xlabel="n", ylabel="", xticks=range(2, LAST + 1), yticks=(5, 10), over=0.5, origin=(1.5, 0), zero="")
    for n in range(2, LAST + 1):
        a.point((n, n - 1), color="ink", hollow=True)
    for n in range(8, LAST + 1):
        a.point((n, n - 8), color="accent", r=2.2)
    a.arrow((11, 3.4), (11, 9.6), both=True, color="muted", width=0.6)
    a.label((11, 6.5), "7", pos="right", gap=4)
    a.label((12, 11), r"\text{boundary: } n - 1", pos="above left", gap=3)
    a.label((12, 4), r"n - 8", pos="below right", color="accent", gap=3)
    a.text((4.5, 11), "singular set empty", pos="center")
