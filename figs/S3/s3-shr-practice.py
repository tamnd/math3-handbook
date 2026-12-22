"""S3, Chapter 6, fig:shr-practice. Four pictures for the first exercise: (a) 15 counters on 5 plates, 3 on each; (b) 8 socks in 4 pairs; (c) 20 counters on 4 plates, 5 on each; (d) 18 counters in 3 rows of 6.

Method: group() of the kit for the plates; a sock is a polygon with a foot turned to the right, two socks of a pair a little apart; array() of the school kit for (d). Two rows of two panels. The code checks 15, 8, 20 and 18.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import array, kid

from s3kit import FILL, LINE, check, group


def sock(c, x, y):
    c.polygon([(x, y), (x + 0.3, y), (x + 0.3, y - 0.55), (x + 0.6, y - 0.55), (x + 0.6, y - 0.85),
               (x, y - 0.85)], color="ink", width=LINE, fill=FILL)
    c.segment((x, y - 0.12), (x + 0.3, y - 0.12), color="ink", width=0.4)


ALT = ("Four panels in two rows. (a) 5 plates with 3 counters each. (b) 4 pairs of socks in a row. (c) 4 plates "
       "with 5 counters each, 3 over 2. (d) An array of counters in a frame, 3 rows of 6.")


@figure("s3-shr-practice", size=(FULL, 2.6), panels=4, cols=2, alt=ALT)
def practice(a, b, c, d):
    for p in (a, b, c, d):
        kid(p)
    for k in range(5):
        group(a, (k * 1.1, 0.0), 3, r=0.5)
    check("(a)", 5 * 3, 15)
    socks = 0
    for k in range(4):
        sock(b, k * 1.1, 0.0)
        sock(b, k * 1.1 + 0.15, -0.1)
        socks += 2
    check("(b)", socks, 8)
    for k in range(4):
        group(c, (k * 1.1, 0.0), 5, r=0.5)
    check("(c)", 4 * 5, 20)
    pts = array(d, 3, 6, step=0.45, r=0.16)
    check("(d)", len(pts), 18)
