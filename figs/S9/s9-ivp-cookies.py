"""S9, Chapter 11, fig:ivp-cookies. Twelve cookies shared fairly among 2, 3, 4 and 6 friends: each row of the array is
the share of one friend. More friends make more rows, and each row gets shorter; rows times cookies in a row is
always 12."""

from mhb.figlib import FULL, figure
from mhb.figlib import school as s

TOTAL = 12
FRIENDS = [2, 3, 4, 6]


@figure("s9-ivp-cookies", size=(FULL, 1.6), panels=4, share=True, alt="Arrays of 12 counters: 2 rows of 6, 3 rows of 4, 4 rows of 3 and 6 rows of 2.")
def cookies(*cs):
    for c, f in zip(cs, FRIENDS):
        assert TOTAL % f == 0
        each = TOTAL // f
        s.array(c, f, each, step=0.42, r=0.15)
        c.caption = f"{f} friends, {each} each"
