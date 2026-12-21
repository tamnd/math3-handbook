"""C5, Chapter 8, fig:gmm-responsibilities. Two fits of k = 2 components to the 221 eruptions of Old Faithful with a
measured duration, from the 20 runs of EM from the k-means++ starts of NewRng(1). Left: the best run. Right: the
first run that stops at the local maximum. In both panels the first component is the one with the longer mean wait,
each point is coloured by its responsibility for that component, from series1 (1) to series2 (0), and its mark is
a dot or a ring by its hard cluster. The program checks the log-likelihoods -1046.3897 and -1094.62, that 13 runs
reach the first and 7 the second, that no point of the best fit has a responsibility between 0.1 and 0.9, the 82
short eruptions, and the weight 0.63 and the means (82.01, 2.85) and (55.63, 4.55) of the local maximum, with the
standard deviation 1.11 of the duration in its first component."""

import math

import numpy as np

from _gmm import Rng, ellipse, em, estep, geyser, labels, mix, start, uncertain
from mhb.figlib import FULL, figure

X = geyser()
RNG = Rng(1)
RUNS = [em(X, start(RNG, X, 2))[:2] for _ in range(20)]
FINAL = [tr[-1] for _, tr in RUNS]
BEST = RUNS[int(np.argmax(FINAL))][0]
assert round(max(FINAL), 4) == -1046.3897
assert sum(abs(v + 1046.3897) < 0.005 for v in FINAL) == 13 and sum(abs(v + 1094.62) < 0.005 for v in FINAL) == 7
LOCAL = next(m for m, tr in RUNS if abs(tr[-1] + 1094.62) < 0.005)


def ordered(m):
    """The responsibilities and the components, the longer mean wait first."""
    o = np.argsort(-m.mu[:, 0])
    g, _ = estep(X, m)
    return g[:, o], m.mu[o], m.S[o], m.w[o]


FITS = [ordered(BEST), ordered(LOCAL)]
G, MU, S, PI = FITS[0]
assert uncertain(G) == 0 and int((labels(G) == 0).sum()) == 82
assert np.round(MU, 2).tolist() == [[83.98, 1.97], [65.20, 4.38]]
G, MU, S, PI = FITS[1]
assert round(PI[0], 2) == 0.63 and np.round(MU, 2).tolist() == [[82.01, 2.85], [55.63, 4.55]]
assert round(math.sqrt(S[0, 1, 1]), 2) == 1.11
LL = [max(FINAL), -1094.62]

ALT = ("Two scatter plots of the 221 eruptions, wait across and duration up, each with two ellipses. Left, the best "
       "fit: a small blue ellipse holds the short eruptions at long waits, lower right, and a long orange ellipse "
       "tilted down to the right holds the long eruptions; every point is clearly blue or clearly orange. Right, "
       "the local maximum: a tall blue ellipse holds all the waits above about 70 minutes, short and long "
       "eruptions together, and an orange ellipse holds the short waits; points near a wait of 70 have mixed "
       "colours.")

BOX = (38, 112, 0.4, 6.4)


@figure("c5-gmm-responsibilities", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def resp(a, b):
    x0, x1, y0, y1 = BOX
    for c, (g, mu, S, _), ll in zip((a, b), FITS, LL):
        c.view(x0, x1 + 0.3, y0, y1 + 0.3)
        c.axes(x0, x1, y0, y1, xlabel=r"\text{wait}", ylabel=r"\text{duration}", xticks=[50, 70, 90, 110],
               yticks=[1, 2, 3, 4, 5, 6], origin=(x0, y0), zero="", over=0.3)
        lab = labels(g)
        for p, gi, j in zip(X, g[:, 0], lab):
            c.point(tuple(p), color=mix(gi), hollow=bool(j), r=1.0)
        for j, col in enumerate(("series1", "series2")):
            c.path(ellipse(mu[j], S[j]), color=col, width=0.8, dash=("solid", "dashed")[j], closed=True)
            c.point(tuple(mu[j]), color="ink", r=1.6)
        c.caption = rf"$\ell = {ll:.2f}$"
