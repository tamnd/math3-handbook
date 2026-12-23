"""S3, Chapter 8, fig:bts-carry. 4 x 26 written in columns: 26 on top, the times sign and 4 under its ones digit, the carried 2 over the tens column in the accent, and 104 under the line.

Method: each digit is a label at the middle of its column (column 0 is the ones), as columns() of the kit places them; the kit's columns() writes only sums and differences, so this figure places the digits itself. The code checks 4 x 26 = 104 and the carried tens.
"""
from mhb.figlib import figure
from mhb.figlib.school import kid

from s3kit import check

CW, RH = 0.62, 0.78
TOP, BY = 26, 4


def digits(c, s, y, xs):
    for k, ch in enumerate(reversed(s)):
        c.label((xs[k], y), ch, pos="center", size="Large")


ALT = ("A multiplication written in columns: 26 on the top line; a times sign at the left and 4 under the 6 on the "
       "second line; 104 under the line. A small coloured 2 sits above the 2 of 26, in the tens column.")


@figure("s3-bts-carry", size=(2.0, 1.6), alt=ALT)
def carry(c):
    kid(c)
    xs = [-(k + 0.5) * CW for k in range(3)]
    ys = [0.0, -RH, -2 * RH]
    carried, ones = divmod(BY * (TOP % 10), 10)
    check("carried tens", carried, 2)
    check("4 x 26", BY * TOP, 104)
    c.label((xs[1], ys[0] + 0.62 * RH), str(carried), pos="center", size="normalsize", color="accent")
    digits(c, str(TOP), ys[0], xs)
    digits(c, str(BY), ys[1], xs)
    c.label((xs[2] - 0.2 * CW, ys[1]), r"\times", pos="center", size="Large")
    c.segment((xs[2] - 0.75 * CW, ys[1] - 0.5 * RH), (0.1, ys[1] - 0.5 * RH), color="ink", width=1.1)
    digits(c, str(BY * TOP), ys[2], xs)
