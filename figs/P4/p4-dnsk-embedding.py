"""P4, Chapter 13, fig:dnsk-embedding. The walk with the steps +1, -1 that is read off one Brownian path.

Seed 12, mesh 1/500. The time tau_k is the first grid time after tau_{k-1} at which the path has moved by 1 or more,
and the path is put on the level there. So each piece is a new path from the last level.
"""

import numpy as np
from _dnsk import exit_path, thin

from mhb.figlib import FULL, figure

H, K = 1 / 500, 24
rng = np.random.default_rng(12)
path, times, level = [np.zeros(1)], [0.0], [0.0]
for _ in range(K):
    p = exit_path(rng, -1.0, 1.0, H)
    path.append(level[-1] + p[1:])
    times.append(times[-1] + (len(p) - 1) * H)
    level.append(level[-1] + float(p[-1]))
B = np.concatenate(path)
END = max(K, times[-1])
LOW, HIGH = float(B.min()), float(B.max())
if __name__ == "__main__":
    print(times[-1], LOW, HIGH, max(abs(t - k) for k, t in enumerate(times)))

ALT = ("A long ragged path that starts at 0, with 25 dots on it. Neighbouring dots differ in height by exactly 1. A "
       "dashed polygon through the same heights at the whole times runs near the path. In some places it "
       "is ahead of the path or behind it.")


@figure("p4-dnsk-embedding", size=(FULL, 2.2), aspect="auto", alt=ALT)
def draw(c):
    lo, hi = int(np.floor(LOW)), int(np.ceil(HIGH))
    c.axes(0, END, lo - 0.2, hi + 0.2, xlabel="t", ylabel="", xticks=[5, 10, 15, 20],
           yticks=[y for y in range(lo, hi + 1) if y and y % 2 == 0], over=0.7, zero="", halo=True)
    c.curve(thin(H * np.arange(len(B)), B, 420), color="series1", width=0.4)
    c.path([(k, y) for k, y in enumerate(level)], color="series2", width=0.8, dash="dashed")
    for t, y in zip(times, level):
        c.point((t, y), color="ink", r=1.5)
