"""S9, Chapter 3, fig:urt-taxi. A taxi that costs 3 to start and 2 for each km is not a rate: 3 km cost 9, but 6 km
cost 15, not 18. The table doubles the distance (times 2 over the top row), and the price does not double."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

START, PER_KM = 3, 2
KM = [3, 6]


@figure("s9-urt-taxi", size=(FULL, 1.65), alt="A table of a taxi ride: 3 km for 9 and 6 km for 15. An arrow times 2 goes over the distances, and an arrow with the words not times 2 goes under the prices, because 15 is not 2 times 9.")
def taxi(c):
    cols = [(k, START + PER_KM * k) for k in KM]
    assert cols == [(3, 9), (6, 15)] and cols[1][1] != 2 * cols[0][1]
    xs = ratio_table(c, ["distance (km)", "price"], cols, cell=(1.4, 0.7), name_w=2.6, check=False,
                     ops_top=[(0, 1, r"\times 2")], ops_bottom=[(0, 1, r"\text{not}\times 2")])
