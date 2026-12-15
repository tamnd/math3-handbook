"""S9, Chapter 4, fig:spd-convert. 36 km/h in metres and seconds: 36 km in 1 hour is 36,000 m in 3600 s. Divide both
by 60 to get 600 m in 60 s, and by 60 again to get 10 m in 1 s. The table helper asserts one ratio."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

COLUMNS = [(36000, 3600), (600, 60), (10, 1)]


@figure("s9-spd-convert", size=(FULL, 1.45), alt="A ratio table with metres 36000, 600, 10 over seconds 3600, 60, 1, and arrows divided by 60 between the columns.")
def convert(c):
    assert COLUMNS[0] == (36 * 1000, 1 * 60 * 60)
    ratio_table(c, ["metres", "seconds"], COLUMNS, cell=(1.7, 0.7), name_w=2.0, marked=(2,),
                ops_top=[(0, 1, r"\div 60"), (1, 2, r"\div 60")])
