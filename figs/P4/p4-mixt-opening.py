"""P4, Chapter 4, fig:mixt-opening. The distance to the uniform law after k riffle shuffles of 52 cards.

The program computes the exact values with rational numbers and checks the table of Section 4.1.
"""

from _mixt import riffle_tv

from mhb.figlib import FULL, figure

D = [riffle_tv(52, k) for k in range(1, 11)]
assert [f"{d:.3f}" for d in D] == ["1.000"] * 4 + ["0.924", "0.614", "0.334", "0.167", "0.085", "0.043"]

ALT = ("A graph of the total variation distance to the uniform law after k riffle shuffles of 52 cards, for k from 1 "
       "to 10. The points stay at 1 up to k = 4, then fall to 0.924, 0.614, 0.334, 0.167, 0.085 and 0.043. A dashed "
       "line marks the height one quarter.")


@figure("p4-mixt-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 10, 0, 1, xlabel=r"k", ylabel=r"\text{distance}", xticks=range(1, 11), yticks=[0.25, 0.5, 0.75, 1],
           yticklabels=[r"0.25", r"0.5", r"0.75", "1"], over=0.05, zero="")
    c.path([(0, 0.25), (10, 0.25)], color="muted", width=0.6, dash="dashed")
    pts = [(k, d) for k, d in enumerate(D, 1)]
    c.path(pts, color="series1", width=0.6)
    for p in pts:
        c.point(p, color="series1", r=2.0)
    for k in (5, 6, 7, 8):
        c.label((k, D[k - 1]), f"{D[k - 1]:.3f}", pos="below left" if k == 8 else "above right",
                size="scriptsize", gap=4)
