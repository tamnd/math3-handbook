"""C6, Chapter 2, fig:smpl-irregular. Uneven samples of a function with period 1, two guesses, and the errors.

f has the frequencies |k| <= 3, so W = 6, and 9 times with the largest gap delta < 1/6. One step takes the step function
of the rests at the midpoints and keeps its frequencies |k| <= 3. The program checks that each step multiplies the L^2
error by at most delta W.
"""

import numpy as np

from mhb.figlib import FULL, figure

K, W = 3, 6
k = np.arange(-K, K + 1)
coef = np.array([0.15 - 0.2j, 0.25j, 0.45 + 0.1j, 0.1, 0.45 - 0.1j, -0.25j, 0.15 + 0.2j])
times = np.array([0.03, 0.15, 0.22, 0.36, 0.49, 0.55, 0.69, 0.82, 0.93])
gaps = np.diff(np.append(times, times[0] + 1))
delta = float(np.max(gaps))
FACTOR = delta * W
assert round(FACTOR, 2) == 0.84, FACTOR


def at(c, t):
    return (np.exp(2j * np.pi * np.outer(np.atleast_1d(t), k)) @ c).real


mid = times + gaps / 2
left_end = np.append(mid[-1] - 1, mid[:-1])


def step(rest):
    c = np.zeros(2 * K + 1, complex)
    for y, a, b in zip(rest, left_end, mid):
        for i, m in enumerate(k):
            c[i] += y * (b - a if m == 0 else (np.exp(-2j * np.pi * m * a) - np.exp(-2j * np.pi * m * b)) / (2j * np.pi * m))
    return c


guesses = [np.zeros(2 * K + 1, complex)]
for _ in range(8):
    guesses.append(guesses[-1] + step(at(coef, times) - at(guesses[-1], times)))
errs = [float(np.linalg.norm(g - coef) / np.linalg.norm(coef)) for g in guesses]
assert all(b <= FACTOR * a for a, b in zip(errs, errs[1:]))
assert errs[1] > 0.05
assert round(errs[8], 4) == 0.0006, errs[8]

ALT = ("Two panels. Left, over one period: a smooth curve through nine samples at uneven times, the first guess, which "
       "has the same shape and is too low at the hills, and the second guess, which is close to the curve. Right: the "
       "errors of the guesses 0 to 8 on a logarithmic scale. They fall along a steep line, far under the line of the "
       "bound.")
S = np.linspace(0, 1, 241)


@figure("c6-smpl-irregular", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def irregular(left, right):
    top = 1.05 * float(np.max(np.abs(at(coef, S))))
    left.axes(0, 1, -top, top, xlabel="t", ylabel="", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], over=0.05, zero="",
              origin=(0.0, -top))
    left.construction((0, 0), (1, 0))
    for c, col, w, dash in ((coef, "ink", 0.8, "solid"), (guesses[1], "series2", 0.9, "dotted"),
                            (guesses[2], "series1", 0.9, "dashed")):
        left.polyline(list(zip(S.tolist(), at(c, S).tolist())), color=col, width=w, dash=dash)
    for t in times:
        left.point((float(t), float(at(coef, t)[0])), r=1.7)
    left.caption = "the samples and two guesses"
    lg = [float(np.log10(e)) for e in errs]
    low = min(lg) - 0.4
    ticks = [-j for j in range(0, int(-low) + 1, 2)]
    right.axes(0, 8, low, 0, xlabel="k", ylabel="", xticks=range(0, 9, 2), yticks=ticks,
               yticklabels=["1" if j == 0 else "10^{%d}" % j for j in ticks], over=0.4, zero="", origin=(0.0, low))
    right.segment((0, 0), (8, 8 * float(np.log10(FACTOR))), color="muted", width=0.8)
    right.polyline(list(enumerate(lg)), color="series1", width=0.6)
    for p in enumerate(lg):
        right.point(p, r=1.7, color="series1")
    right.caption = "the relative errors and the bound"
