"""C5, Chapter 11, fig:krn-ridge. Gaussian kernel ridge regression of mpg on horsepower for the 392 cars of Auto MPG,
with lam = 1, the mean mpg 23.446 as the offset and the widths sigma = 2, 20 and 100 horsepower. The residual sums of
squares are 6013.3, 7057.8 and 7568.3; refitted on 294 cars (split by seed 20261101), the mean squared errors on the
other 98 cars are 23.82, 20.67 and 22.23. The program checks these numbers."""

import numpy as np

from _krn import car_data, ridge, ridge_predict
from mhb.figlib import FULL, figure

HP, MPG, TR, TE = car_data()
WIDTHS = [2.0, 20.0, 100.0]
GRID = np.linspace(46, 230, 369)
FIT, RSS, MSE = {}, {}, {}
for s in WIDTHS:
    a, m = ridge(HP, MPG, s, 1.0)
    assert round(m, 3) == 23.446
    FIT[s] = ridge_predict(HP, a, m, s, GRID)
    RSS[s] = ((MPG - ridge_predict(HP, a, m, s, HP)) ** 2).sum()
    a2, m2 = ridge(HP[TR], MPG[TR], s, 1.0)
    MSE[s] = ((MPG[TE] - ridge_predict(HP[TR], a2, m2, s, HP[TE])) ** 2).mean()
assert [round(RSS[s], 1) for s in WIDTHS] == [6013.3, 7057.8, 7568.3]
assert [round(MSE[s], 2) for s in WIDTHS] == [23.82, 20.67, 22.23]
assert len(HP) == 392 and HP.min() == 46 and HP.max() == 230
assert 0 < min(FIT[2.0]) and max(FIT[2.0]) < 48
for s, ends in ((20.0, (33.2, 12.5, 206, 15.9)), (100.0, (35.3, 12.9, 187, 14.4))):
    f = FIT[s]
    assert (round(f[0], 1), round(f.min(), 1), int(GRID[f.argmin()]), round(f[-1], 1)) == ends

ALT = ("A scatter plot of 392 cars, horsepower from 46 to 230 across and miles per gallon up. Three fitted curves. "
       "The curve of width 2 wiggles up and down from car to car. The dashed curve of width 20 starts at 33.2 at 46 "
       "horsepower, rises a little, falls to 12.5 near 206 and rises to 15.9 at 230. The curve of width 100 falls "
       "from 35.3 to 12.9 near 187 and ends at 14.4, a gentle bend.")


@figure("c5-krn-ridge", size=(FULL, 2.6), aspect="auto", alt=ALT)
def ridge_fit(c):
    c.axes(40, 240, 0, 50, xlabel=r"\text{horsepower}", ylabel=r"\text{mpg}",
           xticks=[50, 100, 150, 200], yticks=[10, 20, 30, 40], origin=(40, 0), zero="", over=8)
    for h, y in zip(HP, MPG):
        c.point((h, y), color="muted", r=0.9)
    for n, s in enumerate(WIDTHS):
        c.curve(list(zip(GRID, FIT[s])), color=f"series{n + 1}", width=0.9,
                dash=["solid", "dashed", "solid"][n])
        c.label((230, FIT[s][-1]), rf"\sigma = {s:g}", pos=["above right", "right", "below right"][n],
                color=f"series{n + 1}", size="scriptsize")
