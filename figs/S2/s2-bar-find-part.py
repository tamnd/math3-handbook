"""S2, Chapter 8, fig:bar-find-part. Two bars with a missing part: (a) the whole 500 stickers, with the part 326 that the class has and the part ? that it needs; (b) the whole 81 marbles that Ben has now, with the part ? that he had at the start and the part 27 that he won.

Method: bar() of the school kit in each panel, the parts in proportion inside the panel, the whole over a brace; a frame of the same size in both panels keeps the two bars at one scale of drawing. The code checks 500 - 326 = 174 and 81 - 27 = 54.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, kid

from s2kit import check

L = 5.0


ALT = ("Two bars, each with a brace over it. (a) Stickers: the whole 500 is over a bar cut into a shaded part 326 "
       "and a part with a question mark. (b) Marbles: the whole 81 is over a bar cut into a shaded part with a "
       "question mark and a part 27.")


@figure("s2-bar-find-part", size=(FULL, 1.5), panels=2, alt=ALT)
def find_part(a, b):
    check("stickers", 500 - 326, 174)
    check("marbles", 81 - 27, 54)
    for c, parts, labels, whole, cap in ((a, (326, 174), ("326", "?"), "500", "stickers"),
                                         (b, (54, 27), ("?", "27"), "81", "marbles")):
        kid(c)
        bar(c, list(parts), list(labels), unit=L / sum(parts), total=whole, math=False)
        c.path([(-0.1, -0.3), (L + 0.1, 1.6)], color=None)
        c.caption = cap
