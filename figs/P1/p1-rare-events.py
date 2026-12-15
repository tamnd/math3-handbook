"""P1, Chapter 5, fig:dl-rare-events. The horse kick data of Bortkiewicz against the Poisson law.

Panel (a): the numbers of corps-years with k = 0, ..., 4 deaths, 109, 65, 22, 3 and 1 of 200 (bars), and the numbers
200 e^{-0.61} 0.61^k / k! that the fitted Poisson law predicts (dots). Panel (b): the same as fractions of 200, on a
logarithmic scale from 0.001 to 1. The program checks the mean 0.61 and the predicted counts.
"""

import math

from mhb.figlib import FULL, figure, style, tint

DEATHS = [109, 65, 22, 3, 1]
N = sum(DEATHS)
LAM = sum(k * c for k, c in enumerate(DEATHS)) / N
PRED = [N * math.exp(-LAM) * LAM ** k / math.factorial(k) for k in range(5)]
assert N == 200 and abs(LAM - 0.61) < 1e-12
assert [round(x, 2) for x in PRED[:4]] == [108.67, 66.29, 20.22, 4.11]

ALT = ("Two bar charts over 0 to 4 deaths. (a) Bars of heights 109, 65, 22, 3 and 1, with dots at the predicted "
       "counts 108.7, 66.3, 20.2, 4.1 and 0.6, nearly on top of the bars. (b) The same fractions on a logarithmic "
       "scale, where the bars for 3 and 4 deaths are visible and the dots stay close to them.")

H = 1.0 / 30  # height per corps-year in panel (a)
LOG0 = -3.0  # the bottom of the log scale in panel (b)


def logh(f):
    return (math.log10(f) - LOG0) * 1.0


@figure("p1-rare-events", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def rare(a, b):
    for k, c in enumerate(DEATHS):
        a.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, c * H), (k - 0.3, c * H)], fill=tint("accent", 0.55),
                  color="ink", width=style.GRID)
        a.point((k, PRED[k] * H), r=2.0)
    a.axes(-0.6, 4.6, 0, 120 * H, xlabel="k", ylabel="", xticks=range(5), yticks=[50 * H, 100 * H],
           yticklabels=["50", "100"], origin=(-0.6, 0), zero="")
    a.caption = "corps-years with $k$ deaths"
    for k, c in enumerate(DEATHS):
        h = logh(c / N)
        b.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], fill=tint("accent", 0.55),
                  color="ink", width=style.GRID)
        b.point((k, logh(PRED[k] / N)), r=2.0)
    b.axes(-0.6, 4.6, 0, 3.0, xlabel="k", ylabel="", xticks=range(5), yticks=[0, 1, 2, 3],
           yticklabels=["0.001", "0.01", "0.1", "1"], origin=(-0.6, 0), zero="")
    b.caption = "fractions, logarithmic scale"
