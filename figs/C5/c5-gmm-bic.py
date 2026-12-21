"""C5, Chapter 8, fig:gmm-bic. BIC = -2 l + d log n of the mixtures with k = 1 to 5 components, each the best of 20
runs of EM from k-means++ starts that are not held by the floor, with one generator NewRng(1) for all k, as
ChooseBIC does; d = k - 1 + kp + kp(p + 1)/2. Left: the 221 eruptions of Old Faithful with a measured duration (p =
2). Right: the 342 standardized penguins (p = 4). The program checks the log-likelihoods and the BIC values of the
text, the least values 2111.68 at k = 4 and 2549.60 at k = 3, that no kept fit is held, and that for the penguins at
k = 5 the rule discards 5 of the 20 runs, 4 of them with a larger log-likelihood than the kept fit, the largest
-1081.30."""

import numpy as np

from _gmm import FLOOR, Rng, bic_models, em, geyser, held, start
from _kmc import penguins, standardize
from mhb.figlib import FULL, figure

X = geyser()
FM, FL, FB = bic_models(X, 5)
assert np.allclose(FL, [-1191.2843, -1046.3897, -1015.6777, -993.7610, -984.4468], atol=5e-5)
assert np.allclose(FB, [2409.5595, 2152.1591, 2123.1242, 2111.6798, 2125.4402], atol=5e-5)
P, _ = penguins()
Z = standardize(P)
PM, PL, PB = bic_models(Z, 5)
assert np.allclose(PL, [-1516.1493, -1206.7917, -1146.4345, -1121.6256, -1102.3684], atol=5e-5)
assert np.allclose(PB, [3113.9860, 2582.7929, 2549.6006, 2587.5049, 2636.5128], atol=5e-5)
assert int(np.argmin(FB)) + 1 == 4 and int(np.argmin(PB)) + 1 == 3
assert round(min(FB), 2) == 2111.68 and round(min(PB), 2) == 2549.60
assert not any(held(m, len(X)) for m in FM) and not any(held(m, len(Z)) for m in PM)
rng = Rng(1)
for k in range(1, 6):
    runs = [em(Z, start(rng, Z, k))[:2] for _ in range(20)]
    H = [tr[-1] for m, tr in runs if held(m, len(Z), FLOOR)]
    assert len(H) == (5 if k == 5 else 0)
assert sum(h > PL[4] for h in H) == 4 and round(max(H), 2) == -1081.30

ALT = ("Two small plots of BIC against the number of components k from 1 to 5. Left, Old Faithful: BIC falls steeply"
       " from 2410 at k = 1 to 2152 at k = 2, then slowly to its least value 2112 at k = 4, ringed, and rises to "
       "2125 at k = 5. Right, penguins: BIC falls from 3114 at k = 1 to 2583 at k = 2 and to its least value 2550 at"
       " k = 3, ringed, then rises to 2588 and 2637.")


@figure("c5-gmm-bic", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def bicfig(a, b):
    for c, B, (y0, y1, yt), name in zip((a, b), (FB, PB), ((2080, 2440, [2100, 2200, 2300, 2400]),
                                                           (2500, 3150, [2600, 2800, 3000])),
                                        ("Old Faithful", "penguins")):
        c.axes(0.4, 5.6, y0, y1, xlabel="k", ylabel=r"\mathrm{BIC}", xticks=[1, 2, 3, 4, 5], yticks=yt,
               origin=(0.4, y0), zero="", over=0.3)
        pts = list(zip(range(1, 6), B))
        c.path(pts, color="accent", width=0.8)
        for p in pts:
            c.point(p, color="accent", r=1.4)
        k = int(np.argmin(B))
        c.point(pts[k], color="ink", hollow=True, r=3.0)
        c.caption = name
