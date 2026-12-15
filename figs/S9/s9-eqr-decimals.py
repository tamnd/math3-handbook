"""S9, Chapter 2, fig:eqr-decimals. Ratios with decimals and fractions made into whole numbers. (a) 1.5 : 2, times 2,
is 3 : 4. (b) 1/2 : 3/4, times 4, is 2 : 3. The helper checks that each table is in one ratio."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from _s9 import ratio_table


@figure("s9-eqr-decimals", size=(FULL, 1.55), panels=2, share=True, alt="Two ratio tables: 1.5 to 2 times 2 gives 3 to 4; one half to three quarters times 4 gives 2 to 3.")
def decimals(a, b):
    ratio_table(a, ["first", "second"], [(F(3, 2), 2), (3, 4)], name_w=1.6, cell=(1.2, 0.7),
                ops_top=[(0, 1, r"\times 2")])
    a.caption = r"$1.5 : 2$ is $3 : 4$"
    ratio_table(b, ["first", "second"], [(F(1, 2), F(3, 4)), (2, 3)], name_w=1.6, cell=(1.2, 0.7),
                labels=[(r"\tfrac{1}{2}", r"\tfrac{3}{4}"), None], ops_top=[(0, 1, r"\times 4")])
    b.caption = r"$\tfrac{1}{2} : \tfrac{3}{4}$ is $2 : 3$"
