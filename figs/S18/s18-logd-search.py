"""S18, Chapter 7, fig:logd-search (01-logd-question.md).

(a) y = 2^x near x = 3..4 and the line y = 10. (b) The nested intervals [3, 4], [3.3, 3.4], [3.32, 3.33] of the
search by decimals for 2^x = 10.
"""
import math

from mhb.figlib import FULL, figure

X = math.log2(10)
IV = [(3, 4), (3.3, 3.4), (3.32, 3.33)]
assert all(2 ** a < 10 < 2 ** b for a, b in IV)
assert all(a <= X <= b for a, b in IV)
assert all(IV[i][0] <= IV[i + 1][0] and IV[i + 1][1] <= IV[i][1] for i in range(2))


@figure("s18-logd-search", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.25), aspect="auto", alt="Left: the curve y = 2 to the x for x from 2 to 4.2 and the horizontal line y = 10, which meet above a point between 3 and 4; the interval from 3 to 4 is marked on the x-axis. Right: a number line from 3 to 4 with three bars under it: from 3 to 4, from 3.3 to 3.4, and a short bar from 3.32 to 3.33. A dotted vertical line at about 3.32 passes through all three.")
def search(a, b):
    a.axes(1.8, 4.3, 0, 17, xticks=[2, 3, 4], yticks=[4, 8, 10, 16], origin=(1.8, 0), zero="")
    a.function(lambda x: 2 ** x, 1.8, 4.08, n=301, color="accent")
    a.segment((1.8, 10), (4.3, 10), color="muted")
    a.segment((X, 0), (X, 10), color="muted", dash="dotted")
    a.point((X, 10), color="ink")
    a.segment((3, 0), (4, 0), color="ink", width=2.4)
    a.label((2.2, 10), "y = 10", pos="above", color="muted", size="footnotesize")
    a.label((2.6, 2 ** 2.6), "y = 2^x", pos="above left", color="accent")
    a.caption = "the curve and the line"
    b.number_line(3, 4, step=0.1, every=5, arrows="->", over=0.06)
    for i, (u, v) in enumerate(IV):
        y = -0.8 * (i + 1)
        b.segment((u, y), (v, y), color="accent", width=2.4)
        b.label((4.05, y), rf"[{u:g},\ {v:g}]", pos="right", size="footnotesize")
    b.segment((X, 0.15), (X, -0.8 * len(IV) - 0.3), color="muted", dash="dotted")
    b.caption = "three decimals"
