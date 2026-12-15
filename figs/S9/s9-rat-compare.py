"""S9, Chapter 1, fig:rat-compare. Two ways to compare a tree of 12 m with a pole of 4 m. (a) By difference: the tree
is 8 m taller. (b) By ratio: the tree is three poles tall, so the ratio is 3 : 1."""

from mhb.figlib import FULL, figure
from mhb.figlib import school as s
from _s9 import ratio_bars

TREE, POLE = 12, 4
U = 0.36   # cm of the canvas for 1 m


@figure("s9-rat-compare", size=(FULL, 1.25), panels=2, share=True, alt="Bars of 12 m and 4 m. Left: the difference of 8 m as a dashed box. Right: the 12 m bar cut into three bars of 4 m.")
def compare(a, b):
    s.compare_bars(a, TREE, POLE, "12", "4", names=("tree", "pole"), diff="8", unit=U)
    a.caption = "by difference: 8 m more"
    assert TREE % POLE == 0
    ratio_bars(b, [("tree", TREE // POLE), ("pole", 1)], unit=POLE * U, h=0.6, gap=0.35, unit_label="4")
    b.caption = r"by ratio: $12 : 4$ is $3 : 1$"
