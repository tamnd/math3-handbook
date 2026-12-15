"""S13, Chapter 5, fig:box-compare. Parallel box plots of the jumps of classes 7A and 7B on one scale. The median
of 7A lies above the upper quartile of 7B."""

from mhb.figlib import FULL, figure
from _s13 import axis, boxplot, five, nf
from box_data import JUMP_A, JUMP_B


@figure("s13-box-compare", size=(FULL, 1.9), alt="Two box plots on one scale from 110 to 190 centimetres. Class 7A: whiskers from 128 to 142 and from 163 to 182, a box from 142 to 163 and the median 152. Class 7B: whiskers from 118 to 132 and from 148 to 160, a box from 132 to 148 and the median 140. A dashed line at 152 shows that the median of 7A lies to the right of the whole box of 7B.")
def compare(c):
    fa, fb = five(JUMP_A), five(JUMP_B)
    assert fa == (128, 142, 152, 163, 182) and fb == (118, 132, 140, 148, 160)
    assert fa[2] > fb[3]
    X = axis(c, 110, 190, ux=0.055, step=5, every=2, at=(0.75, 0.0), name="length of the jump in cm")
    for fiv, y, name in ((fa, 1.2, "class 7A"), (fb, 0.5, "class 7B")):
        boxplot(c, X, fiv, y=y, h=0.34, values=True)
        c.text((0.6, y), name, pos="left", size="footnotesize")
    c.path([(X(fa[2]), 0.86), (X(fa[2]), 0.3)], color="accent", width=0.7, dash="dashed")
    c.text((X(fa[2]) + 0.04, 0.77), f"median of 7A, ${nf(fa[2])}$", pos="right", size="scriptsize")
