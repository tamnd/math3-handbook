"""S9, Chapter 7, fig:pch-increase. An increase of 15 % on 60 in two steps and in one step. (a) Two steps: 15 % of 60
is 9, and 60 + 9 = 69. (b) One step: a double number line with 100 % over 60 and 115 % over 69, so the new value is
1.15 times the old one."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line
from s9kit_pch import change_bar


@figure("s9-pch-increase", size=(FULL, 1.5), panels=2, ratios=(1, 1.1), share=False, alt="Left: a bar of 100 percent over 60 with 15 percent added, 115 percent over 69. Right: a double number line with 0, 100 and 115 percent over 0, 60 and 69.")
def increase(a, b):
    assert Fraction(15, 100) * 60 == 9
    change_bar(a, 0, 100, 115, 0.045, value_base="60", value_new="69", pct_base="")
    a.caption = "two steps: $60 + 9 = 69$"
    double_line(b, [0, 100, 115], [0, 60, 69], length=5.0, top_end=115, names=(r"\%", "amount"), marked=(2,),
                top_labels=["0", "100", "115"], gap=1.2, size="small")
    b.caption = r"one step: $1.15 \times 60 = 69$"
