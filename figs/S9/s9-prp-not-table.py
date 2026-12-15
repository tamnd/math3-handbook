"""S9, Chapter 9, fig:prp-not-table. A non-example: the ages of Leo and Ben, who is 3 years older. The values Ben / Leo
are 1.6, 1.3 and 1.15, not equal, so the ages are not proportional."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table
from s9kit_prp import values_under

PAIRS = [(5, 8), (10, 13), (20, 23)]


@figure("s9-prp-not-table", size=(FULL, 1.3), alt="A table: Leo 5, 10, 20 over Ben 8, 13, 23. Under the columns: 8 divided by 5 is 1.6, 13 divided by 10 is 1.3, 23 divided by 20 is 1.15.")
def not_table(c):
    assert all(b - a == 3 for a, b in PAIRS)
    xs = ratio_table(c, ["Leo's age", "Ben's age"], PAIRS, cell=(2.4, 0.7), name_w=2.4, check=False)
    values_under(c, xs, PAIRS, -0.05)
