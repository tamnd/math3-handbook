"""C5, Chapter 8, fig:gmm-steps. EM with k = 2 on the 221 eruptions of Old Faithful with a measured duration, wait
against duration in minutes, from the start of NewRng(10): the k-means++ seeds (50, 5.45) and (70, 3.70) as means,
the covariance of all the points (divisor n) for both components, and the weights 1/2. The panels show the start and
the fit after 3, 10 and 21 steps, with the ellipses at Mahalanobis distance 2, solid and dashed, and the hard
clusters as dots in the two series colours. The start ellipses run past the frame. The program checks the log-
likelihoods -1262.39, -1108.49, -1054.88 and -1046.39, the 21 steps to convergence, and the means (59.79, 4.49) and
(80.16, 2.84) after 3 steps."""

import math

import numpy as np

from _gmm import Rng, ellipse, em, estep, geyser, labels, start
from mhb.figlib import FULL, figure

X = geyser()
M0 = start(Rng(10), X, 2)
assert M0.mu.tolist() == [[50, 5.45], [70, 3.70]]
_, TRACE, STEPS = em(X, M0)
assert STEPS == 21
SHOW = [0, 3, 10, 21]
assert [round(TRACE[t], 2) for t in SHOW] == [-1262.39, -1108.49, -1054.88, -1046.39]
PANELS = []
for t in SHOW:
    m, tr, _ = em(X, M0, t, tol=-math.inf)
    assert len(tr) == t + 1 and abs(tr[-1] - TRACE[t]) < 1e-9
    PANELS.append((t, m, labels(estep(X, m)[0])))
assert np.round(PANELS[1][1].mu, 2).tolist() == [[59.79, 4.49], [80.16, 2.84]]
assert X[:, 0].min() >= 43 and X[:, 0].max() <= 108 and X[:, 1].min() > 0.8 and X[:, 1].max() <= 5.45

ALT = ("Four scatter plots of the same 221 eruptions, wait across and duration up, in two rows. Each shows two "
       "ellipses, one solid and one dashed, and colours each dot by its hard cluster. At the start the two ellipses "
       "are large and of the same shape, centred at (50, 5.45) and (70, 3.70), and the frame cuts the first one. "
       "After 3 steps, with log-likelihood -1108.49, one ellipse near (60, 4.5) is flat and the other, near (80, "
       "2.8), is tall. After 10 and 21 steps the second shrinks onto the short eruptions at the lower right, the "
       "first covers the long eruptions, tilted down to the right, and the log-likelihood reaches -1046.39.")

BOX = (38, 112, 0.4, 6.4)


@figure("c5-gmm-steps", size=(FULL, 3.5), panels=4, cols=2, aspect="auto", alt=ALT)
def steps(*panels):
    x0, x1, y0, y1 = BOX
    for c, (t, m, lab) in zip(panels, PANELS):
        c.view(x0, x1 + 0.3, y0, y1)
        c.axes(x0, x1, y0, y1, xlabel=r"\text{wait}", ylabel=r"\text{duration}", xticks=[50, 70, 90, 110],
               yticks=[1, 2, 3, 4, 5, 6], origin=(x0, y0), zero="", over=0.3)
        for p, j in zip(X, lab):
            c.point(tuple(p), color=("series1", "series2")[j], r=0.9)
        for j, col in enumerate(("series1", "series2")):
            c.path(ellipse(m.mu[j], m.S[j]), color=col, width=0.8, dash=("solid", "dashed")[j], closed=True)
            c.point(tuple(m.mu[j]), color="ink", r=1.6)
        name = "start" if t == 0 else f"{t} steps"
        c.caption = rf"{name}, $\ell = {TRACE[t]:.2f}$"
