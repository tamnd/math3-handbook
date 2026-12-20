"""C5, Chapter 1, fig:dmx-concentration. Simulated data: 100 points with independent coordinates uniform on [0, 1],
and one more such point q, in dimension d. The curve is the median over 50 trials of the ratio of the largest to the
smallest distance from q to the 100 points, and the band runs from the 10th to the 90th percentile; both axes are
logarithmic. The seed is 2026 (numpy default_rng). The program checks the medians 16.5 at d = 2, 2.56 at d = 10,
1.34 at d = 100 and 1.09 at d = 1000."""

import math

import numpy as np

from mhb.figlib import WIDE, figure, tint

DIMS = [2, 3, 5, 10, 20, 50, 100, 200, 500, 1000]
rng = np.random.default_rng(2026)
MED, LO, HI = [], [], []
for d in DIMS:
    r = []
    for _ in range(50):
        X = rng.random((100, d))
        q = rng.random(d)
        s = np.sqrt(((X - q) ** 2).sum(1))
        r.append(s.max() / s.min())
    MED.append(np.median(r))
    LO.append(np.quantile(r, 0.1))
    HI.append(np.quantile(r, 0.9))
GOT = {d: m for d, m in zip(DIMS, MED)}
assert (round(GOT[2], 1), round(GOT[10], 2), round(GOT[100], 2), round(GOT[1000], 2)) == (16.5, 2.56, 1.34, 1.09)
assert all(a > b for a, b in zip(MED, MED[1:]))
lg = math.log10

ALT = ("A falling curve on log-log axes, dimension from 2 to 1000 across and the ratio of the largest to the "
       "smallest distance from 1 to 100 up, with a shaded band around it. The ratio is about 16 at dimension 2, "
       "2.6 at 10, 1.3 at 100 and 1.09 at 1000, and the band narrows as it falls.")


@figure("c5-dmx-concentration", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def concentration(c):
    c.axes(0, 3.05, 0, 2.0, xlabel="d", ylabel=r"\text{ratio}", xticks=[0, 1, 2, 3],
           xticklabels=["1", "10", "100", "1000"], yticks=[0, lg(2), lg(5), 1, lg(20), lg(50), 2],
           yticklabels=["1", "2", "5", "10", "20", "50", "100"], zero="", over=0.1)
    band = [(lg(d), lg(v)) for d, v in zip(DIMS, LO)] + [(lg(d), lg(v)) for d, v in zip(DIMS[::-1], HI[::-1])]
    c.path(band, color=None, closed=True, fill=tint("accent", 0.8), layer=1)
    c.curve([(lg(d), lg(m)) for d, m in zip(DIMS, MED)], color="accent")
    for d, m in zip(DIMS, MED):
        c.point((lg(d), lg(m)), color="accent", r=1.3)
