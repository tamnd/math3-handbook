"""D5, Chapter 12, fig:expc-success. How many of 1000 random patterns of e errors bit flipping corrects in G_1000.

RIGHT[e-1] is the number for e errors. TestSuccess of examples/D5/expander tests this list.
"""

from mhb.figlib import FULL, figure

RIGHT = [
    999, 1000, 1000, 997, 994, 992, 997, 994, 994, 993, 992, 985, 989, 986, 989, 989, 986, 985, 980, 978, 963,
    965, 923, 908, 862, 805, 766, 700, 622, 527, 479, 386, 280, 236, 178, 101, 88, 54, 34, 22, 8, 5, 5, 3, 0, 1,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
assert len(RIGHT) == 60 and [RIGHT[e - 1] for e in (20, 30, 40)] == [978, 527, 22]

ALT = ("A curve with a point for each number of errors from 1 to 60. It stays near 1 up to 20 errors, falls through 0.53 at "
       "30 errors, and is near 0 from 40 errors on.")


@figure("d5-expc-success", size=(FULL, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 60, 0, 1, xlabel="", ylabel="", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 0.5, 1],
           yticklabels=["0", "0.5", "1"], grid=True, over=0)
    pts = [(e, r / 1000) for e, r in enumerate(RIGHT, 1)]
    c.curve(pts, color="accent", width=1.0)
    c.points(pts, color="accent", r=1.3)
    c.text((60, 0.02), "errors", pos="above left", size="footnotesize", color="muted")
    c.text((40, 0.75), "fraction of words corrected", pos="right", size="footnotesize", color="muted")
