"""C6, Chapter 4, fig:fltr-wiener. A noisy record, the output of its Wiener filter, and the spectra.

The signal is x[n] = 0.9 x[n-1] + sqrt(0.19) v[n] with normal v of variance 1, so its covariance is 0.9^|k|. White noise
of variance 1 is added. The filter has 21 taps. The program checks the spectrum 0.19/(1.81 - 1.8 cos w) at 0 and pi and
the mean square errors of the record and of the output over 20000 samples."""

import math

import numpy as np

from mhb.figlib import FULL, figure

from _fltr import PI
from _ltis import Ax, noise, recursion

N = 20000
X = recursion(0.9, math.sqrt(0.19), noise(2, N + 200))[200:]
Y = [x + w for x, w in zip(X, noise(3, N))]
K = np.arange(-10, 11)
R = 0.9 ** np.abs(np.subtract.outer(K, K)) + np.eye(21)
H = np.linalg.solve(R, 0.9 ** np.abs(K))
assert abs(1 - H @ 0.9 ** np.abs(K) - 0.21796) < 5e-6
Z = np.convolve(Y, H, mode="same")
E0 = float(np.mean((np.array(Y) - X) ** 2))
E1 = float(np.mean((Z - X)[10:-10] ** 2))
assert abs(E0 - 1) < 0.03 and abs(E1 - 0.218) < 0.01, (E0, E1)


def spec(w):
    return 0.19 / (1.81 - 1.8 * math.cos(w))


assert abs(spec(0) - 19) < 1e-9 and abs(spec(PI) - 1 / 19) < 1e-12

ALT = ("Three plots. The first has 150 samples of a slow random signal as a thin line and the noisy record jumping "
       "around it. In the second the output of the filter follows the signal closely. The third has the spectra on a "
       "logarithmic scale: the signal falls from 19 to 0.05 and crosses the constant 1 of the noise. The response of the "
       "filter falls from 0.95 to 0.05.")
AT = 1000


@figure("c6-fltr-wiener", size=(FULL, 1.95), panels=3, aspect="auto", share=False, alt=ALT)
def wiener(cs):
    for c, data, cap in ((cs[0], Y, "the record"), (cs[1], Z, "the output")):
        c.view(-0.25, 1.85, -0.1, 1.35)
        ax = Ax(c, (0, 150), (-4.2, 4.2), 1.6, 1.25, xticks=[(50, ""), (100, "100")],
                yticks=[(-2, "-2"), (0, "0"), (2, "2")], xlabel="n", origin=(0, -4.2))
        ax.curve([(n, data[AT + n]) for n in range(150)], color="series1", width=0.7)
        ax.curve([(n, X[AT + n]) for n in range(150)], color="ink", width=0.6)
        c.caption = cap
    c = cs[2]
    c.view(-0.35, 1.85, -0.1, 1.35)
    ax = Ax(c, (0, PI), (-1.5, 1.45), 1.5, 1.25, xticks=[(PI / 2, ""), (PI, r"\pi")], xlabel=r"\omega", origin=(0, -1.5),
            yticks=[(-1, "0.1"), (0, "1"), (1, "10")])
    ws = [PI * i / 200 for i in range(201)]
    ax.curve([(w, math.log10(spec(w))) for w in ws], color="series1", width=1.1)
    ax.curve([(0, 0), (PI, 0)], color="series2", width=1.0, dash="dashed")
    ax.curve([(w, math.log10(spec(w) / (spec(w) + 1))) for w in ws], color="series3", width=1.1, dash="dotted")
    c.label(ax(0.3, math.log10(spec(0.3))), "S_x", pos="right", color="series1", size="scriptsize", gap=5)
    c.label(ax(2.7, 0), "S_w", pos="above", color="series2", size="scriptsize", gap=3)
    c.label(ax(1.0, math.log10(spec(1.0) / (1 + spec(1.0)))), r"\frac{S_x}{S_x + S_w}", pos="left", color="series3",
            size="scriptsize", gap=5)
    c.caption = "spectra and response"
