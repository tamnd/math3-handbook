"""A2, Chapter 8, fig:cip-fourier-sums. Partial Fourier sums of the sawtooth.

The sawtooth is f(x) = (pi - x)/2 on 0 < x < 2 pi. Its Fourier coefficients for the inner product
<f, g> = (1/2 pi) int_0^{2 pi} conj(f) g are c_0 = 0 and c_k = -i/(2k), so the partial sum S_N f, the orthogonal
projection of f on the span of e^{ikx} for |k| <= N, is sin x + sin(2x)/2 + ... + sin(Nx)/N. The panels show S_1,
S_3 and S_10 over f. Near the jump at 0 and 2 pi the sums overshoot by about 9 percent of the jump (Gibbs). The method:
the program computes c_k by numerical integration, checks c_k = -i/(2k), and checks that |f - S_N| falls with N.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

f = lambda x: (np.pi - x) / 2
xs = np.linspace(0, 2 * np.pi, 20001)[1:-1]
dx = xs[1] - xs[0]
for k in range(1, 6):
    ck = np.sum(np.exp(-1j * k * xs) * f(xs)) * dx / (2 * np.pi)
    assert abs(ck - (-1j / (2 * k))) < 1e-3
S = lambda x, N: sum(np.sin(k * x) / k for k in range(1, N + 1))
err = [np.sqrt(np.sum((f(xs) - S(xs, N)) ** 2) * dx / (2 * np.pi)) for N in (1, 3, 10)]
assert err[0] > err[1] > err[2]

ALT = ("Three graphs over the interval from 0 to 2 pi. Each shows a grey falling straight line, the sawtooth, from "
       "pi/2 down to -pi/2, and a coloured wavy curve. The curve is one full sine wave in the first graph, a wavier "
       "curve in the second, and in the third a curve close to the line that overshoots near both ends.")

TICKS = [np.pi, 2 * np.pi]


@figure("a2-cip-fourier-sums", size=(FULL, 1.75), panels=3, aspect="auto", alt=ALT)
def fourier_sums(*cvs):
    x = np.linspace(0, 2 * np.pi, 600)
    for cv, N in zip(cvs, (1, 3, 10)):
        cv.view(-0.3, 2 * np.pi + 0.8, -2.1, 2.1)
        cv.axes(0, 2 * np.pi, -1.9, 1.9, xlabel="", ylabel="", xticks=TICKS, xticklabels=["", ""],
                yticks=[-1, 1], zero="0", over=0.25)
        # The curves cross the axis at pi and end at 2 pi, so the two tick labels go to the clear side.
        cv.label((np.pi, 0), r"\pi", pos="below left", size="footnotesize")
        cv.label((2 * np.pi, 0), r"2\pi", pos="below right", size="footnotesize")
        cv.segment((0.01, f(0.01)), (2 * np.pi - 0.01, f(2 * np.pi - 0.01)), color="muted", width=style.VECTOR)
        cv.curve(list(zip(x, S(x, N))), color="accent", width=style.CURVE)
        cv.caption = f"$S_{{{N}}}f$"
