"""P4, Chapter 8, fig:brp-martingale. The ratios Z_n / m^n of 60 simulated lines with Lotka's law, from numpy seed 12.

The program checks that each surviving path changes by a factor of less than 1.3 after n = 40, and by much more up to n = 20.
"""

import numpy as np

from _brp import lotka, sizes
from mhb.figlib import FULL, figure

LAW, N, LINES = lotka(), 60, 60
M = float(LAW @ np.arange(11))
rng = np.random.default_rng(12)
W = [np.array(sizes(rng, LAW, N)) / M ** np.arange(N + 1) for _ in range(LINES)]
LIVE = sorted((w for w in W if w[-1] > 0), key=lambda w: w[-1])
DEAD = [w for w in W if w[-1] == 0]

if __name__ == "__main__":
    print("alive", len(LIVE), "last values", [round(float(w[-1]), 2) for w in LIVE])
    print("spread after 40", [round(float(w[40:].max() / w[40:].min()), 3) for w in LIVE])
    print("spread up to 20", [round(float(w[:21].max() / w[:21].min()), 1) for w in LIVE])

assert len(LIVE) <= 6
assert all(w[40:].max() / w[40:].min() < 1.3 for w in LIVE)
assert all(w[:21].max() / w[:21].min() > 5 for w in LIVE)
COLS = ["series1", "series2", "series3", "series4", "series5", "ink"]

ALT = (f"The ratios W_n for n from 0 to 60. {len(LIVE)} coloured paths belong to the lines that are alive at n = 60. "
       "They go up and down a lot for small n and are nearly level at the end, at different heights. The grey paths of "
       "the other lines fall to 0, most of them in the first steps.")


@figure("p4-brp-martingale", size=(FULL, 2.4), aspect="auto", alt=ALT)
def martingale(c):
    top = 5 * float(np.ceil(max(w.max() for w in W) / 5))
    c.axes(0, N, 0, top, xlabel="n", ylabel="W_n", xticks=[10, 20, 30, 40, 50, 60],
           yticks=[int(t) for t in np.arange(5, top + 1, 5)], over=1.5)
    for w in DEAD:
        end = int(np.argmax(w == 0))
        c.curve([(n, float(w[n])) for n in range(end + 1)], color="muted", width=0.4)
    for i, w in enumerate(LIVE):
        c.curve([(n, float(x)) for n, x in enumerate(w)], color=COLS[i], width=0.9)
