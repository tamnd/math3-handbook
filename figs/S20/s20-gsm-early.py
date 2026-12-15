"""S20, Chapter 5, fig:gsm-early (03-gsm-savings.md).

The accounts of Ana and Tom at 6 % a year, from age 25 to 65, one dot for each year. Ana pays 2000 at the end of
each of the years of age 25 to 34, so at age a <= 35 she has 2000 (1.06^(a-25) - 1) / 0.06, and after that her
26 361.59 grows by 1.06 each year to 151 407.56. Tom pays 2000 at the end of each year from 35 to 64, so at age
a >= 35 he has 2000 (1.06^(a-35) - 1) / 0.06, which is 158 116.37 at 65. Tom passes Ana at age 62.
"""
from mhb.figlib import FULL, figure

i, P = 0.06, 2000
ana = [P * ((1 + i) ** min(a - 25, 10) - 1) / i * (1 + i) ** max(a - 35, 0) for a in range(25, 66)]
tom = [0.0 if a < 35 else P * ((1 + i) ** (a - 35) - 1) / i for a in range(25, 66)]
assert round(ana[10], 2) == 26361.59 and round(ana[40], 2) == 151407.56 and round(tom[40], 2) == 158116.37
assert ana[36] > tom[36] and ana[37] < tom[37]  # Tom passes Ana at age 62
U = 10000


@figure("s20-gsm-early", size=(FULL * 0.9, 2.3), aspect="auto", alt="Axes with age from 25 to 65 and money up to 160 000. Ana's dots rise from 0 to about 26 000 at age 35 and keep rising without new payments, to 151 407.56 at 65. Tom's dots stay at 0 until 35, then rise faster and faster to 158 116.37 at 65. Tom passes Ana at age 62.")
def early(c):
    c.axes(25, 65.8, 0, 16.5, xlabel=r"\text{age}", ylabel="", origin=(25, 0), zero="",
           xticks=[25, 35, 45, 55, 65], yticks=[5, 10, 15], yticklabels=["50\\,000", "100\\,000", "150\\,000"])
    for a in range(25, 66):
        c.point((a, ana[a - 25] / U), color="series1", r=1.5)
        c.point((a, tom[a - 25] / U), color="series2", r=1.5)
    c.path([(35, 0), (35, 16)], color="light", dash="dashed", width=0.6)
    c.text((58, ana[33] / U), "Ana", pos="above left", size="footnotesize", color="series1")
    c.text((59, tom[34] / U), "Tom", pos="below right", size="footnotesize", color="series2")
    c.text((30, 4.5), "Ana pays in", size="scriptsize", color="series1")
    c.text((45, 14.5), "Tom pays in from 35", size="scriptsize", color="series2")
