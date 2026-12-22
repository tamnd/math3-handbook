"""C6, Chapter 3, fig:fftp-periodogram. Periodograms of white noise: a short record, a long one, and a mean of 16.

The program checks that the scatter does not fall with the length, and that the mean of 16 divides the variance by 16."""

import numpy as np

from _fftp import noise
from mhb.figlib import FULL, figure

N, K = 256, 16
w = noise(1, N * K)


def periodogram(x):
    return np.abs(np.fft.rfft(x)) ** 2 / len(x)


short, long = periodogram(w[:N]), periodogram(w)
mean = np.mean([periodogram(w[j * N:(j + 1) * N]) for j in range(K)], axis=0)
inner = [p[1:-1] for p in (short, long, mean)]
assert [len(p) for p in inner] == [127, 2047, 127]
for p, v, tol in zip(inner, (1, 1, 1 / K), (0.6, 0.15, 0.03)):
    assert abs(float(np.var(p)) - v) < tol and abs(float(np.mean(p)) - 1) < 0.25, (np.mean(p), np.var(p))
TOP = 9
ALT = ("Three panels over the frequencies from 0 to one half. Left, 256 samples: a rough line that jumps between 0 and "
       "about 5. Middle, 4096 samples: many more jumps, as high or higher. Right, the mean of 16 periodograms: a line "
       "that stays near the dashed line at 1.")


@figure("c6-fftp-periodogram", size=(FULL, 2.2), panels=3, share=False, aspect="auto", alt=ALT)
def panels(*cs):
    assert float(np.max(long)) < TOP + 1
    for c, p, name in zip(cs, (short, long, mean), (r"$256$ samples", r"$4096$ samples", r"mean of $16$ segments")):
        c.axes(0, 0.5, 0, TOP, xlabel="", ylabel="", xticks=[0, 0.25, 0.5], yticks=range(0, TOP + 1, 3), over=0.0, zero="0")
        f = np.linspace(0, 0.5, len(p))
        c.polyline(list(zip(f.tolist(), p.tolist())), color="accent", width=0.35 if len(p) > 1000 else 0.6)
        c.segment((0, 1), (0.5, 1), color="ink", width=0.7, dash="dashed")
        c.caption = name
