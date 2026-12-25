"""P4, Chapter 13, fig:dnsk-lil. Four walks with 10^7 steps +1, -1 on a logarithmic scale of time.

Seed 21. Panel b has the largest value of S_m / psi(m) over n <= m <= 10^7. In each of 220 columns of the scale panel a
keeps the least and the largest value.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N, COLS = 10 ** 7, 220
rng = np.random.default_rng(21)
n = np.arange(10, N + 1, dtype=np.float64)
LG = np.log10(n)
PSI = np.sqrt(2 * np.log(np.log(n)))
CUT = np.searchsorted(LG, np.linspace(1, 7, COLS + 1))
CUT[-1] = len(n)
ROOTS, TAILS = [], []
for _ in range(4):
    s = np.cumsum(2 * rng.integers(0, 2, N, dtype=np.int8) - 1, dtype=np.int32)[9:] / np.sqrt(n)
    keep = set()
    for i, j in zip(CUT[:-1], CUT[1:]):
        if j > i:
            keep |= {int(i + np.argmin(s[i:j])), int(i + np.argmax(s[i:j]))}
    keep = sorted(keep | {0, len(n) - 1})
    ROOTS.append([(round(float(LG[k]), 4), round(float(s[k]), 3)) for k in keep])
    q = np.maximum.accumulate((s / PSI)[::-1])[::-1]
    TAILS.append([(1 + 6 * k / 300, round(float(q[min(len(n) - 1, np.searchsorted(LG, 1 + 6 * k / 300))]), 3))
                  for k in range(301)])
assert sum(t[0][1] > 1 for t in TAILS) == 2 and all(t[-1][1] < 0.6 for t in TAILS)
if __name__ == "__main__":
    print([(min(y for _, y in r), max(y for _, y in r)) for r in ROOTS], [(t[0], t[-1]) for t in TAILS])

ALT = ("Two panels with a logarithmic scale from 10 to 10 million. In panel a four ragged paths move between two "
       "dashed curves that open extremely slowly from about 1.3 to about 2.4 above and below the axis. In panel b four "
       "falling stair curves are drawn with a dashed line at the height 1. Two of them start above it, and all end "
       "below 0.6.")


@figure("p4-dnsk-lil", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    ticks = {"xticks": [1, 3, 5, 7], "xticklabels": ["10", "10^3", "10^5", "10^7"]}
    a.axes(1, 7.6, -3, 3, xlabel="n", ylabel="", yticks=[-2, 2], over=0.6, zero="", halo=True, **ticks)
    b.axes(1, 7, 0, 1.5, xlabel="n", ylabel="", yticks=[1], over=0.6, zero="", halo=True, **ticks)
    env = [(1 + k / 10, math.sqrt(2 * math.log(math.log(10) * (1 + k / 10)))) for k in range(61)]
    for sign in (1, -1):
        a.curve([(x, sign * y) for x, y in env], color="ink", width=0.9, dash="dashed")
    b.path([(1, 1), (7, 1)], color="ink", width=0.9, dash="dashed")
    for i in range(4):
        a.curve(ROOTS[i], color=f"series{i + 1}", width=0.4)
        b.curve(TAILS[i], color=f"series{i + 1}", width=0.9)
