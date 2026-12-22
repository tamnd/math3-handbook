"""N13, Chapter 5, fig:hlp-slopes. The sizes of the pieces of a cusp, a corner and a jump on a logarithmic scale.

The three functions have the period 1. The program finds their pieces with the fast Fourier transform of 2^16 samples and
fits a line to the logarithm of the sup for 4 <= j <= 10. The slopes are -1/2, -1 and 0 with errors below 0.02.
"""

import numpy as np

from mhb.figlib import FULL, figure

n = 2 ** 16


def eta(s):
    return np.where(s > 0, np.exp(-1 / np.where(s > 0, s, 1)), 0.0)


def phi(x):
    x = np.abs(x)
    return eta(2 - x) / (eta(2 - x) + eta(x - 1))


X = np.arange(n) / n
K = np.abs(np.fft.fftfreq(n, 1 / n))
SINE = np.sin(np.pi * X)
JUMP = np.sign(np.round(np.sin(2 * np.pi * X), 12))
J = np.arange(1, 11)


def sizes(f):
    c = np.fft.fft(f)
    return [float(np.log2(np.max(np.abs(np.fft.ifft(c * (phi(K / 2.0 ** j) - phi(2 * K / 2.0 ** j))))))) for j in J]


ROWS = [(sizes(np.sqrt(SINE)), -0.5, r"|\sin \pi x|^{1/2}"), (sizes(SINE), -1.0, r"|\sin \pi x|"),
        (sizes(JUMP), 0.0, r"\operatorname{sgn} \sin 2\pi x")]
LINES = []
for y, slope, _ in ROWS:
    a, b = np.polyfit(J[3:], y[3:], 1)
    print("slope", a)
    assert abs(a - slope) < 0.02
    LINES.append(np.mean(np.array(y[3:]) - slope * J[3:]))

ALT = ("Three rows of dots against j = 1, ..., 10, from j = 2 on each close to a thin line. The top row is level near -1.3, "
       "the middle row falls by 1/2 at each step to about -7.4, and the lowest row falls by 1 at each step to about -12.2.")
for (y, _, _), end in zip(ROWS, (-7.4, -12.2, -1.3)):
    assert abs(y[-1] - end) < 0.06
assert max(abs(v - b - slope * j) for (y, slope, _), b in zip(ROWS, LINES) for j, v in zip(J[1:], y[1:])) < 0.06


@figure("n13-hlp-slopes", size=(FULL * 0.8, 2.9), aspect="auto", alt=ALT)
def slopes(c):
    c.axes(0, 10, -14, 0, xlabel="j", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[-4, -8, -12], origin=(0, -14), zero="", over=0.4)
    for (y, slope, tex), b in zip(ROWS, LINES):
        c.path([(0.6, b + 0.6 * slope), (10, b + 10 * slope)], color="muted", width=0.7)
        for j, v in zip(J, y):
            c.point((int(j), v), color="accent", r=1.8)
        c.label((7, b + 7 * slope), tex, pos="above right" if slope else "above", size="scriptsize", gap=4)
