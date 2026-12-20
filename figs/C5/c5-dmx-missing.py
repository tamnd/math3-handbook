"""C5, Chapter 1, fig:dmx-missing. The 398 cars of Auto MPG on a scatter of horsepower against weight. The 392 cars
with a horsepower are grey dots; the 6 cars without one get the mean horsepower 104.47 and are drawn as accent dots
on the dashed line of the mean. The program checks the 6 names and weights, the mean, the sample variance 1481.57 of
the observed values, the variance 1459.18 after mean imputation, and the factor 391/397 between them."""

import numpy as np

from _dmx import auto
from mhb.figlib import WIDE, figure

HP, WT, NAME = auto()
OBS = ~np.isnan(HP)
MEAN = HP[OBS].mean()
FILLED = np.where(OBS, HP, MEAN)
MISS = [(NAME[i], WT[i]) for i in np.flatnonzero(~OBS)]
assert MISS == [("ford pinto", 2046), ("ford maverick", 2875), ("renault lecar deluxe", 1835),
                ("ford mustang cobra", 2905), ("renault 18i", 2320), ("amc concord dl", 3035)]
assert round(MEAN, 2) == 104.47
V_OBS, V_FILL = HP[OBS].var(ddof=1), FILLED.var(ddof=1)
assert (round(V_OBS, 2), round(V_FILL, 2)) == (1481.57, 1459.18)
assert abs(V_FILL / V_OBS - 391 / 397) < 1e-12

ALT = ("A scatter plot of cars with weight from 1600 to 5100 pounds across and horsepower from 46 to 230 up. The "
       "grey points rise from light, weak cars to heavy, strong cars. Six accent points sit on a dashed horizontal "
       "line at 104.5, at weights from 1835 to 3035. The three lightest, at 1835, 2046 and 2320 "
       "pounds, lie above every grey car within 100 pounds of their weight, except one car near 2320 pounds. "
       "The other three lie inside the grey cloud.")


@figure("c5-dmx-missing", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def missing(c):
    c.axes(1400, 5300, 30, 245, xlabel=r"\text{weight (lb)}", ylabel=r"\text{horsepower}",
           xticks=[2000, 3000, 4000, 5000], yticks=[50, 100, 150, 200], origin=(1400, 30), zero="", over=120)
    for w, h in zip(WT[OBS], HP[OBS]):
        c.point((w, h), color="muted", r=0.9)
    c.segment((1400, MEAN), (5300, MEAN), color="accent", width=0.6, dash="dashed")
    c.label((5300, MEAN), r"\bar{x} = 104.5", pos="above left", color="accent", size="footnotesize")
    for w in WT[~OBS]:
        c.point((w, MEAN), color="accent", r=1.8)
