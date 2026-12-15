"""S9, Chapter 3, fig:urt-common-amount. The packs of the opening, 6 pots for 54 and 8 pots for 64, taken to the same
number of pots, 24: four packs of the first cost 216, three packs of the second cost 192."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

A, B = (6, 54), (8, 64)
N = 24


@figure("s9-urt-common-amount", size=(FULL, 1.75), panels=2, share=True, alt="Two ratio tables. The first goes from 6 pots for 54 to 24 pots for 216 by times 4. The second goes from 8 pots for 64 to 24 pots for 192 by times 3.")
def common(a, b):
    for c, (n, p) in ((a, A), (b, B)):
        k = N // n
        assert n * k == N
        ratio_table(c, ["pots", "price"], [(n, p), (N, p * k)], cell=(1.2, 0.7), name_w=1.6, marked=(1,),
                    ops_top=[(0, 1, rf"\times {k}")])
        c.caption = f"{N} pots cost {p * k}"
    assert A[1] * (N // A[0]) > B[1] * (N // B[0])
