"""N8, Chapter 9, fig:fagr-characters. Real parts of characters of Z/16Z as discrete waves.

The character chi_k takes the value e^(2 pi i jk/16) at j. The panels show Re chi_k(j) = cos(2 pi jk/16) for j = 0, ...,
15 as stems, and the curve cos(2 pi kx/16) through them, for k = 1, 3, 8 and 13. The program checks that chi_13 is the
conjugate of chi_3, so the real parts for k = 13 and k = 3 are equal at every j, and that chi_8(j) = (-1)^j.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 16


def chi(k, j):
    return cmath.exp(2j * math.pi * ((j * k) % N) / N)


for j in range(N):
    assert abs(chi(13, j) - chi(3, j).conjugate()) < 1e-12
    assert abs(chi(8, j) - (-1) ** j) < 1e-12

ALT = ("Four panels with 16 stems each, for j from 0 to 15, whose ends lie on a cosine curve. For k = 1 the curve has "
       "one period, for k = 3 three periods, for k = 8 the stems alternate between 1 and -1, and for k = 13 the curve has "
       "thirteen periods but the stems are the same as those for k = 3.")


@figure("n8-fagr-characters", size=(FULL, 2.7), panels=4, cols=2, aspect="auto", alt=ALT)
def characters(*cs):
    for k, c in zip((1, 3, 8, 13), cs):
        c.axes(0, 16, -1.1, 1.1, xlabel="j", ylabel="", xticks=[4, 8, 12, 16], yticks=[-1, 1], over=0.5, zero="",
               bare=("x4", "x8", "x12", "x16"))
        c.function(lambda x, k=k: math.cos(2 * math.pi * k * x / N), 0, 16, n=700, color="series2", width=0.5)
        for j in range(N):
            v = chi(k, j).real
            c.segment((j, 0), (j, v), color="series1", width=0.8)
            c.point((j, v), color="series1", r=1.5)
        c.label((8, 1.5), rf"\operatorname{{Re}} \chi_{{{k}}}(j)", pos="center", size="scriptsize")
