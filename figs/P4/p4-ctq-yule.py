"""P4, Chapter 6, fig:ctq-yule. Six Yule paths and their ratios to the mean.

The holding time in n has the law Exp(n). The program runs six paths from 1 up to the time 8, from one generator with
numpy seed 2, and draws N_t on a log scale and e^{-t} N_t. It checks that each ratio changes by at most 0.25 from t = 6
to t = 8, and that the ratios at the time 8 differ by more than 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PATHS, END = 6, 8.0
rng = np.random.default_rng(2)
JUMPS = []
for _ in range(PATHS):
    t, n, out = 0.0, 1, []
    while True:
        t += rng.exponential(1 / n)
        if t > END:
            break
        n += 1
        out.append(t)
    JUMPS.append(np.array(out))


def number(j, t):
    """N_t for the path with the jump times j."""
    return 1 + int(np.searchsorted(j, t, side="right"))


W = [math.exp(-END) * number(j, END) for j in JUMPS]
assert all(abs(math.exp(-6) * number(j, 6) - w) < 0.25 for j, w in zip(JUMPS, W))
assert max(W) - min(W) > 1

if __name__ == "__main__":
    print("ratios at 8:", ", ".join(f"{w:.3f}" for w in W))

ALT = ("Two panels over the times 0 to 8. (a) Six step curves on a log scale from 1 to about 10000. After the time 3 "
       "they are nearly parallel to the dashed line e^t. (b) The ratios of the same six paths to e^t. They move a lot "
       "at first and settle at different levels by about the time 6.")
COLS = ["series1", "series2", "series3", "series4", "series5", "muted"]


@figure("p4-ctq-yule", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def yule(a, b):
    top = 4.0
    a.axes(0, END, 0, top, xlabel="t", ylabel="N_t", xticks=[2, 4, 6, 8], yticks=[0, 1, 2, 3, 4],
           yticklabels=["1", "10", "10^2", "10^3", "10^4"], over=0.3, origin=(0, 0))
    hi = 0.5 * math.ceil(2 * max(max(math.exp(-t) * number(j, t) for t in np.linspace(0, END, 801)) for j in JUMPS))
    b.axes(0, END, 0, hi, xlabel="t", ylabel=r"e^{-t} N_t", xticks=[2, 4, 6, 8],
           yticks=[k for k in range(1, int(hi) + 1)], over=0.3, origin=(0, 0))
    for j, col in zip(JUMPS, COLS):
        pts, qts = [(0.0, 0.0)], [(0.0, 1.0)]
        t0, m = 0.0, min(len(j), 30)
        for n in range(1, m + 1):
            t = float(j[n - 1])
            pts += [(t, math.log10(n)), (t, math.log10(n + 1))]
            qts += [(s, n * math.exp(-s)) for s in np.linspace(t0, t, 5)[1:]] + [(t, (n + 1) * math.exp(-t))]
            t0 = t
        for t in np.linspace(t0, END, 60)[1:]:
            n = number(j, t)
            pts.append((float(t), math.log10(n)))
            qts.append((float(t), n * math.exp(-t)))
        a.curve(pts, color=col, width=0.6)
        b.curve(qts, color=col, width=0.6)
    a.path([(0, 0), (END, END / math.log(10))], color="ink", width=0.7, dash="dashed")
    a.caption = "log scale, with $e^t$ dashed"
    b.caption = "ratio to the mean"
