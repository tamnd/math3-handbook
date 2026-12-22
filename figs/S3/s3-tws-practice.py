"""S3, Chapter 11, fig:tws-practice. Four bars for the exercises: (a) 4 equal parts of 9 with a question mark over the whole; (b) a whole of 42 over 6 equal parts with a question mark in each; (c) Ben's bar of 8 and Kim's bar of 4 parts of 8 with a question mark under it; (d) 3 equal parts of 7 and a part of 5 with a question mark over the whole.

Method: bar() of the school kit in four panels with one unit; in (c) a brace under Kim's bar and the names as text. The code checks the answers 36, 7, 32 and 26.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, kid

from s3kit import check

U = 0.17
H = 0.6


ALT = ("Four bar models. (a) 4 equal parts, each 9, with a brace and a question mark over the whole. (b) 6 equal "
       "parts, each with a question mark, and 42 over the whole. (c) Ben: a bar of 8; Kim, under it: 4 parts of 8, "
       "with a brace and a question mark under Kim's bar. (d) 3 parts of 7 and a shorter part of 5, with a question "
       "mark over the whole.")


@figure("s3-tws-practice", size=(FULL, 3.4), panels=4, cols=2, alt=ALT)
def practice(a, b, c, d):
    for p in (a, b, c, d):
        kid(p)
    check("answers", [4 * 9, 42 // 6, 4 * 8, 3 * 7 + 5], [36, 7, 32, 26])
    bar(a, [9] * 4, ["9"] * 4, unit=U, h=H, total="?", math=False)
    bar(b, [7] * 6, ["?"] * 6, unit=U, h=H, total="42", math=False)
    bar(c, [8], ["8"], at=(0, 0), unit=U, h=H, math=False)
    n = bar(c, [8] * 4, ["8"] * 4, at=(0, -1.0), unit=U, h=H, math=False)
    c.brace((n, -1.1), (0, -1.1), "?", math=False)
    c.text((-0.15, H / 2), "Ben", pos="left")
    c.text((-0.15, -1.0 + H / 2), "Kim", pos="left")
    bar(d, [7, 7, 7, 5], ["7", "7", "7", "5"], unit=U, h=H, total="?", math=False)
