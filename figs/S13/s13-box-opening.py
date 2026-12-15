"""S13, Chapter 5, fig:box-opening. The standing long jumps of two classes, 15 pupils each, as two dot plots: the
dots overlap, and it is hard to say which class jumps further."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot
from box_data import JUMP_A, JUMP_B


@figure("s13-box-opening", size=(FULL, 1.6), alt="Two dot plots on scales from 110 to 190 centimetres. Class 7A: 15 dots spread from 128 to 182. Class 7B: 15 dots spread from 118 to 160. The two groups of dots overlap over most of their length.")
def opening(c):
    assert len(JUMP_A) == len(JUMP_B) == 15
    for data, y, name in ((JUMP_A, 0.8, "class 7A"), (JUMP_B, 0.0, "class 7B")):
        X = axis(c, 110, 190, ux=0.055, step=5, every=2, at=(0.75, y),
                 name="length of the jump in cm" if y == 0 else None, numbers=y == 0)
        dotplot(c, data, X, y=y, gap=0.15, r=1.8)
        c.text((0.6, y + 0.1), name, pos="left", size="footnotesize")
