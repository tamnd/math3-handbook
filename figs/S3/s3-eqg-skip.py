"""S3, Chapter 1, fig:eqg-skip. Counting in fives: (a) 6 hands of 5 fingers, drawn as 6 plates of 5 counters in two rows, with the running totals; (b) the same count as 6 hops of 5 on a number line from 0 to 30.

Method: (a) group() of the kit, 3 plates in each row, the total under each plate; (b) line_with_ticks() from 0 to 30 with a number at each 5, and hop() from each multiple of 5 to the next. The code checks that the last total and the last hop both end at 30.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, group, hop, line_with_ticks

GROUPS, EACH = 6, 5


@figure("s3-eqg-skip", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.35))
def skip(a, b):
    kid(a)
    kid(b)
    total = 0
    for k in range(GROUPS):
        i, j = divmod(k, 3)
        x, y = j * 1.3, -i * 1.75
        group(a, (x, y), EACH, r=0.55)
        total += EACH
        a.text((x, y - 0.8), str(total))
    check("fingers", total, 30)
    a.caption = "6 groups of 5"
    X = line_with_ticks(b, 0, 30, scale=0.2, step=5, small=1, size="normalsize")
    for k in range(GROUPS):
        hop(b, X(k * EACH), X((k + 1) * EACH), height=0.55)
    check("hops", GROUPS * EACH, 30)
    b.caption = "6 hops of 5"
