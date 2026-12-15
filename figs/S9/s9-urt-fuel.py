"""S9, Chapter 3, fig:urt-fuel. A car uses 6 litres of fuel for every 100 km. For a trip of 350 km: halve to 50 km for
3 litres, then multiply by 7 to get 350 km for 21 litres."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

COLS = [(100, 6), (50, 3), (350, 21)]


@figure("s9-urt-fuel", size=(FULL, 1.6), alt="A ratio table of kilometres and litres: 100 and 6, then 50 and 3 after dividing by 2, then 350 and 21 after multiplying by 7.")
def fuel(c):
    ratio_table(c, ["distance (km)", "fuel (L)"], COLS, cell=(1.4, 0.7), name_w=2.6, marked=(2,),
                ops_top=[(0, 1, r"\div 2"), (1, 2, r"\times 7")])
