"""S13, Chapter 4, fig:spr-outlier. When the longest homework time grows from 44 to 80 minutes, the range grows
from 24 to 60, and the interquartile range stays 10."""

from mhb.figlib import FULL, figure, tint
from _s13 import axis, dotplot, five, nf
from spr_data import HOMEWORK, HOMEWORK_BIG, bracket


@figure("s13-spr-outlier", size=(FULL, 2.4), alt="Two dot plots on scales from 15 to 85 minutes. Top: the 12 homework times from 20 to 44, with the range 24 and the interquartile range 10 marked. Bottom: the same times, but 44 is now 80. The range arrow is much longer, 60, and the interquartile range is still 10.")
def outl(c):
    for data, y, name in ((HOMEWORK, 1.3, None), (HOMEWORK_BIG, 0.0, "minutes of homework")):
        lo, q1, md, q3, hi = five(data)
        X = axis(c, 15, 85, ux=0.066, step=5, every=2, at=(0.1, y), name=name)
        c.polygon([(X(q1), y), (X(q3), y), (X(q3), y + 0.4), (X(q1), y + 0.4)], fill=tint("accent", 0.85),
                  color=None)
        dotplot(c, data, X, y=y, gap=0.14, r=1.7)
        bracket(c, X(lo), X(hi), y + 0.75, f"range ${nf(hi - lo)}$")
        c.text((X(q3) + 0.05, y + 0.45), f"interquartile range ${nf(q3 - q1)}$", pos="right", size="scriptsize")
    assert five(HOMEWORK)[1:4] == five(HOMEWORK_BIG)[1:4]
