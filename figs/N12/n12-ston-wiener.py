"""N12, Chapter 5, fig:ston-wiener. Wiener's theorem: time means of the squared return amplitude.

For the oscillator vector (e_0 + e_1)/sqrt 2, with eigenvalues 2 pi and 6 pi, the amplitude <x, exp(-itA) x> is
(exp(-2 pi i t) + exp(-6 pi i t))/2, of squared modulus cos^2(2 pi t). For the normalized Gaussian 2^{1/4} exp(-pi x^2)
under -d^2/dx^2 it is (1 + 2 pi i t)^{-1/2}, of squared modulus (1 + 4 pi^2 t^2)^{-1/2}. The mixed vector
(e_0 + e_1)/2 + 2^{-1/4} exp(-pi x^2) has the amplitude (exp(-2 pi i t) + exp(-6 pi i t))/4 + (1 + 2 pi i t)^{-1/2}/2,
and its point masses are 1/4 and 1/4, so its time mean tends to 1/16 + 1/16 = 1/8. (a) The two squared amplitudes on
[0, 3]. (b) The three time means over [0, T] for 0 < T <= 20, with the limits 1/2, 0 and 1/8 dashed. The program
checks the Gaussian amplitude by quadrature in the frequency variable, and the means at T = 20 against the limits.
"""

import numpy as np

from mhb.figlib import FULL, figure


def osc_amp(t):
    return (np.exp(-2j * np.pi * t) + np.exp(-6j * np.pi * t)) / 2


def gauss_amp(t):
    return 1 / np.sqrt(1 + 2j * np.pi * t)


XI = np.linspace(-6, 6, 120001)
for t in (0.3, 1.0, 2.5):
    num = np.trapezoid(np.sqrt(2) * np.exp(-2 * np.pi * XI * XI) * np.exp(-4j * np.pi ** 2 * t * XI * XI), XI)
    assert abs(num - gauss_amp(t)) < 1e-9
    assert abs(abs(osc_amp(t)) ** 2 - np.cos(2 * np.pi * t) ** 2) < 1e-12

TS = np.linspace(0, 20, 200001)
CURVES = {
    "osc": np.abs(osc_amp(TS)) ** 2,
    "gauss": np.abs(gauss_amp(TS)) ** 2,
    "mixed": np.abs(osc_amp(TS) / 2 + gauss_amp(TS) / 2) ** 2,
}
MEANS = {}
for key, y in CURVES.items():
    cum = np.concatenate([[0.0], np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(TS))])
    MEANS[key] = cum[1:] / TS[1:]
assert abs(MEANS["osc"][-1] - 0.5) < 0.01
g20 = float(np.arcsinh(40 * np.pi) / (40 * np.pi))
assert abs(MEANS["gauss"][-1] - g20) < 1e-6 and g20 < 0.05
assert abs(MEANS["mixed"][-1] - 0.125) < 0.02
STEP = 200
TM = TS[1:][::STEP]

ALT = ("Two panels. Left: on [0, 3], the curve cos^2(2 pi t), oscillating between 0 and 1 with period 1/2, and the "
       "decaying curve (1 + 4 pi^2 t^2)^{-1/2}. Right: on (0, 20], the running means: one settles at the dashed level "
       "1/2, one falls toward 0, and the mean for the mixed vector settles near the dashed level 1/8.")


@figure("n12-ston-wiener", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def wiener(a, b):
    a.axes(0, 3, 0, 1.1, xlabel="t", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1])
    a.function(lambda t: float(np.cos(2 * np.pi * t) ** 2), 0, 3, n=600, color="series1")
    a.function(lambda t: float(abs(gauss_amp(t)) ** 2), 0, 3, n=300, color="series2")
    b.axes(0, 21.5, 0, 1.1, xlabel="T", ylabel="", xticks=[10, 20], yticks=[0.5, 1])
    for lev in (0.5, 0.125):
        b.curve([(0, lev), (20, lev)], color="ink", width=0.7, dash="dashed")
    for key, col in (("osc", "series1"), ("gauss", "series2"), ("mixed", "series3")):
        b.curve([(float(t), float(m)) for t, m in zip(TM, MEANS[key][::STEP])], color=col)
    b.label((20, 0.5), r"\tfrac12", pos="above left", size="scriptsize")
    b.label((20, 0.125), r"\tfrac18", pos="above left", size="scriptsize")
    a.caption = r"$|\langle x, e^{-itA} x \rangle|^2$"
    b.caption = r"time means over $[0, T]$"
