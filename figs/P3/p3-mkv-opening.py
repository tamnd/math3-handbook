"""P3, Chapter 12, fig:mkv-opening. Paths of the AR(1) chain X_{n+1} = a X_n + e_{n+1}.

numpy seed 1 draws standard normal noise for five paths of 200 steps from X_0 = 0, and uses the same noise for
a = 0.5 in panel (a) and a = 1 in panel (b). The program checks that the paths of panel (a) stay in [-5, 5] and
that the mean square of their values after step 20 is within 0.4 of 4/3.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(1)
N = 200
NOISE = rng.standard_normal((5, N))


def paths(a):
    x = np.zeros((5, N + 1))
    for n in range(N):
        x[:, n + 1] = a * x[:, n] + NOISE[:, n]
    return x


HALF, ONE = paths(0.5), paths(1.0)
assert np.abs(HALF).max() < 5 and abs((HALF[:, 21:] ** 2).mean() - 4 / 3) < 0.4
LO, HI = float(np.floor(ONE.min() / 5) * 5), float(np.ceil(ONE.max() / 5) * 5)

ALT = ("Two panels of five random paths each against n up to 200. (a) For a = 0.5 the paths wiggle around 0 and "
       "stay between about -4 and 4. (b) For a = 1 the same noise gives paths that wander far from 0 and spread "
       "out as n grows.")

SER = ["series1", "series2", "series3", "series4", "series5"]
XT = dict(xticks=[0.5, 1, 1.5, 2], xticklabels=["50", "100", "150", "200"])


@figure("p3-mkv-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 2, -5, 5, xlabel="n", ylabel="X_n", yticks=[-4, -2, 2, 4], over=0.1, origin=(0, -5), zero="", **XT)
    a.segment((0, 0), (2, 0), color="light", width=0.4)
    for i in range(5):
        a.curve([(n / 100, float(HALF[i, n])) for n in range(N + 1)], color=SER[i], width=0.5)
    a.caption = r"$a = 0.5$"
    b.axes(0, 2, LO, HI, xlabel="n", ylabel="", over=0.1, origin=(0, LO), zero="", **XT)
    b.segment((0, 0), (2, 0), color="light", width=0.4)
    for i in range(5):
        b.curve([(n / 100, float(ONE[i, n])) for n in range(N + 1)], color=SER[i], width=0.5)
    b.caption = r"$a = 1$"
