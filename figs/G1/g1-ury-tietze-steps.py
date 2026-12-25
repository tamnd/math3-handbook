"""G1, Chapter 7, fig:ury-tietze-steps. Three steps of the Tietze approximation on a closed set of the line.

A = [0, 1.5] u [2.5, 4] and f(x) = sin(2x) on A, with values in [-1, 1]. Step n takes the error e = f - S_{n-1} on A,
bounded by c = (2/3)^(n-1), the closed sets A- = {e <= -c/3} and A+ = {e >= c/3}, and the function
v = (c/3)(2u - 1) with u = d(x, A-) / (d(x, A-) + d(x, A+)), as in the proof of thm:ury-tietze (when one of the sets
is empty, v is the constant c/3 or -c/3, or 0). Then S_n = S_{n-1} + v. The panels show f on A, thick, and S_1, S_2,
S_3 on [-0.5, 4.5]. The program samples A at 4001 points and checks |v| <= c/3 everywhere and |f - S_n| <= (2/3)^n
on A, the two bounds of the proof (with a margin for the sampling).
"""

import numpy as np

from mhb.figlib import FULL, figure

XA = np.concatenate([np.linspace(0, 1.5, 2001), np.linspace(2.5, 4, 2000)])
F = np.sin(2 * XA)
XS = np.linspace(-0.5, 4.5, 1001)


def dist(xs, pts):
    if len(pts) == 0:
        return None
    return np.min(np.abs(xs[:, None] - pts[None, :]), axis=1)


def step(err, c, xs):
    lo, hi = XA[err <= -c / 3], XA[err >= c / 3]
    if len(lo) and len(hi):
        a, b = dist(xs, lo), dist(xs, hi)
        return (c / 3) * (2 * a / (a + b) - 1)
    return np.full(len(xs), c / 3 if len(lo) == 0 and len(hi) else (-c / 3 if len(lo) else 0.0))


S_A, S_X = np.zeros(len(XA)), np.zeros(len(XS))
PARTS = []
for n in (1, 2, 3):
    c = (2 / 3) ** (n - 1)
    err = F - S_A
    assert np.abs(err).max() <= c + 1e-3
    vA, vX = step(err, c, XA), step(err, c, XS)
    assert np.abs(vX).max() <= c / 3 + 1e-12
    S_A, S_X = S_A + vA, S_X + vX
    assert np.abs(F - S_A).max() <= (2 / 3) ** n + 1e-3
    PARTS.append(S_X.copy())
ALT = ("Three panels with the same axes. In each, a thick curve on two intervals of the x-axis is the given function "
       "on A, a sine wave. A thin curve over the whole range is the sum after one, two and three steps. The first "
       "sum is a rough step between minus one third and one third; the third is closer to the sine wave on A, but it "
       "stays between about -0.7 and 0.7 and is flat where the wave goes higher or lower. It joins the two pieces "
       "across the gap.")


@figure("g1-ury-tietze-steps", size=(FULL, 1.55), panels=3, alt=ALT)
def steps(a, b, c):
    for k, (cv, s) in enumerate(zip((a, b, c), PARTS)):
        cv.axes(-0.5, 4.5, -1.15, 1.15, xlabel="x", ylabel="", xticks=(1, 2, 3, 4), yticks=(-1, 1), halo=True)
        for lo, hi in ((0, 2001), (2001, 4001)):
            cv.curve(list(zip(XA[lo:hi], F[lo:hi])), color="ink", width=1.6)
        cv.curve(list(zip(XS, s)), color="accent", width=0.8)
        cv.label((2.0, 0.85), f"S_{k + 1}", pos="center", size="footnotesize", color="accent")
