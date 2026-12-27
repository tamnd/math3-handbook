"""N24, Chapter 8, fig:rhpr-small-norm. The error of the Neumann series for G(t) = 1 + delta cos(theta).

With delta = 2r/(1 + r^2) the exact limit from outside is Phi^-(t) = 1/(1 + r/t). The sums use T F = -(the negative
frequencies of delta cos(theta) F). The error is the norm in L^2 of the circle, the root of the sum of the squares of the
Fourier coefficients. The program checks the error bound of the theorem and the slopes 1, 2, 3 for small delta.
"""

import math

from mhb.figlib import FULL, figure

N = 400


def exact(delta):
    r = (1 - math.sqrt(1 - delta * delta)) / delta
    return [(-r) ** k for k in range(N)]              # the coefficient of t^{-k}


def errors(delta):
    """The errors of the sums with 1, 2 and 3 terms."""
    term, total, out = [1.0] + [0.0] * (N - 1), [0.0] * N, []
    want = exact(delta)
    for _ in range(3):
        total = [a + b for a, b in zip(total, term)]
        out.append(math.sqrt(sum((a - b) ** 2 for a, b in zip(total, want))))
        term = [0.0] + [-delta / 2 * (term[k - 1] + (term[k + 1] if k + 1 < N else 0)) for k in range(1, N)]
    return out


DELTAS = [10 ** (-2 + 1.98 * i / 60) for i in range(61)]
DATA = [errors(d) for d in DELTAS]
for _d, _e in zip(DELTAS, DATA):
    for _n in range(3):
        assert _e[_n] <= _d ** (_n + 1) / math.sqrt(1 - _d * _d) + 1e-12
for _n in range(3):
    _slope = math.log(DATA[6][_n] / DATA[0][_n]) / math.log(DELTAS[6] / DELTAS[0])
    assert abs(_slope - (_n + 1)) < 0.01

ALT = ("Three rising curves in a picture with logarithmic scales, delta from 0.01 to 1. The curve for one term is the highest and has "
       "the slope 1, the curve for two terms has the slope 2, and the curve for three terms is the lowest and has the slope 3. "
       "At the right side the three curves come together.")


@figure("n24-rhpr-small-norm", size=(FULL * 0.72, 2.6), aspect="auto", alt=ALT)
def small_norm(c):
    lo = -7
    c.axes(-2, 0, lo, 0.3, xlabel=r"\delta", ylabel="", xticks=[-2, -1, 0], xticklabels=["0.01", "0.1", "1"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.12, zero="", origin=(-2, lo))
    names = ("1 term", "2 terms", "3 terms")
    for n in range(3):
        pts = [(math.log10(d), math.log10(e[n])) for d, e in zip(DELTAS, DATA)]
        c.curve(pts, color=f"series{n + 1}", width=1.3, dash=("solid", "dashed", "dotted")[n])
        c.text(pts[22], names[n], pos="above left" if n == 0 else "below right", size="scriptsize", color=f"series{n + 1}", gap=3)
