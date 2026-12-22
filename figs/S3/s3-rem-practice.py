"""S3, Chapter 7, fig:rem-practice. Four pictures for the first exercise: (a) 11 counters, 3 plates of 3 and 2 left; (b) 14 counters, 4 plates of 3 and 2 left; (c) 7 socks, 3 pairs and 1 left; (d) 18 counters, 4 rows of 4 and 2 in a last row.

Method: group() of the kit for the plates, loose counters of the same size for the rest; a sock is a polygon with a foot turned to the right; counter() of the school kit on a grid for (d), the last row in ring counters. Two rows of two panels. The code checks 11, 14, 7 and 18.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import counter, kid

from s3kit import FILL, LINE, THIN, check, group


def sock(c, x, y):
    c.polygon([(x, y), (x + 0.3, y), (x + 0.3, y - 0.55), (x + 0.6, y - 0.55), (x + 0.6, y - 0.85),
               (x, y - 0.85)], color="ink", width=LINE, fill=FILL)
    c.segment((x, y - 0.12), (x + 0.3, y - 0.12), color="ink", width=0.4)


def plates(c, n, size, loose):
    for k in range(n):
        group(c, (k * 0.95, 0.0), size, r=0.4, step=0.24, dot=0.09)
    for k in range(loose):
        c.circle(((n - 1) * 0.95 + 0.7 + k * 0.26, 0.0), 0.09, color="ink", width=THIN, fill=FILL)
    return n * size + loose


ALT = ("Four panels in two rows. (a) 3 plates with 3 counters each, and 2 loose counters to the right. (b) 4 plates "
       "with 3 counters each, and 2 loose counters. (c) 7 socks: 3 pairs and 1 sock alone at the right. (d) 4 rows "
       "of 4 solid counters, and under them a short row of 2 white ring counters.")


@figure("s3-rem-practice", size=(FULL, 2.6), panels=4, cols=2, alt=ALT)
def practice(a, b, c, d):
    for p in (a, b, c, d):
        kid(p)
    check("(a)", plates(a, 3, 3, 2), 11)
    check("(b)", plates(b, 4, 3, 2), 14)
    socks = 0
    for k in range(3):
        sock(c, k * 1.1, 0.0)
        sock(c, k * 1.1 + 0.15, -0.1)
        socks += 2
    sock(c, 3 * 1.1 + 0.1, 0.0)
    check("(c)", socks + 1, 7)
    n = 0
    for k in range(18):
        i, j = divmod(k, 4)
        counter(d, (j * 0.45, -i * 0.45), 0.16, "ring" if i == 4 else "full")
        n += 1
    check("(d)", n, 18)
