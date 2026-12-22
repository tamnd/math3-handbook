"""S2, Chapter 1, fig:zero-place. Three numbers with the digits 3, 5 and a zero, in place value charts: (a) 305 has no tens, (b) 350 has no ones, (c) 35 has no hundreds.

Method: place_chart() for each number with the counts from its digits; an empty column stays empty and gets the digit 0 under it, except the hundreds of 35, where no digit is written. The code checks the three values.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, place_chart

COLW = (1.9, 1.4, 1.3)


ALT = ("Three place value charts with the columns hundreds, tens and ones. (a) 305: 3 flats, an empty tens column "
       "and 5 small cubes, with 3, 0 and 5 under the columns. (b) 350: 3 flats, 5 rods and an empty ones column, "
       "with 3, 5 and 0 under it. (c) 35: an empty hundreds column, 3 rods and 5 small cubes, with only 3 and 5 "
       "under it.")


@figure("s2-zero-place", size=(FULL, 1.75), panels=3, alt=ALT)
def zero(a, b, c):
    for p, n in ((a, 305), (b, 350), (c, 35)):
        kid(p)
        h, t, o = n // 100, n // 10 % 10, n % 10
        check(str(n), 100 * h + 10 * t + o, n)
        mids = place_chart(p, h, t, o, colw=COLW, h=1.9, u=0.14, fs=0.4, digits=False,
                           heads=("hundreds", "tens", "ones"))
        for k, (d, x) in enumerate(zip((h, t, o), mids)):
            if n < 100 and k == 0:
                continue
            p.label((x, -0.15), str(d), pos="below", size="large", gap=2)
        p.caption = str(n)
