"""C6, Chapter 6, fig:tfrq-windows. Two tones and two clicks, seen with a long and with a short window.

The signal is e^(2 pi i 100 t) + e^(2 pi i 120 t) minus the clicks c delta at the times -5 ms and 5 ms, with c^2 = 2e-4 s.
For the Gaussian window with the spread sigma the transform V f(x, xi) is the sum over the tones nu of
g^(xi - nu) e^(-2 pi i x (xi - nu)) and over the clicks s of -c g(s - x) e^(-2 pi i xi s). The tints show where |V f|^2 is
above 0.003, 0.008, 0.016 and 0.026. The program checks the rules of the text: the mean of the tones over a period has a dip
at 110 Hz for sigma = 24 ms and none for 2 ms, and the clicks have a dip at 0 for 2 ms and none for 24 ms.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

TONES, CLICKS, C = (100, 120), (-0.005, 0.005), -math.sqrt(2e-4)
LEVELS = (0.003, 0.008, 0.016, 0.026)
SHARE = (0.8, 0.6, 0.35, 0.05)


def density(u, s):
    return np.exp(-u * u / (2 * s * s)) / (math.sqrt(2 * math.pi) * s)


def spectrogram(x, xi, sigma):
    s = 1 / (4 * math.pi * sigma)
    v = sum(np.sqrt(density(xi - nu, s)) * np.exp(-2j * np.pi * x * (xi - nu)) for nu in TONES)
    v = v + sum(C * np.sqrt(density(t - x, sigma)) * np.exp(-2j * np.pi * xi * t) for t in CLICKS)
    return np.abs(v) ** 2


for sigma, tones, clicks in ((0.024, True, False), (0.002, False, True)):
    s = 1 / (4 * math.pi * sigma)
    assert (2 * density(10, s) < density(0, s) + density(20, s)) == tones
    assert (2 * density(0.005, sigma) < density(0, sigma) + density(0.01, sigma)) == clicks


def loops(z, xs, ys, lv):
    """The border of the set {z >= lv}: the closed loops of marching squares, with the set on their left."""
    z = np.pad(z, 1, constant_values=lv - 1e-9)
    xs = [xs[0], *xs, xs[-1]]
    ys = [ys[0], *ys, ys[-1]]

    def cut(p, q):
        a, b = z[p], z[q]
        t = (lv - a) / (b - a)
        return (xs[p[1]] + t * (xs[q[1]] - xs[p[1]]), ys[p[0]] + t * (ys[q[0]] - ys[p[0]]))

    go = {}
    for i in range(z.shape[0] - 1):
        for j in range(z.shape[1] - 1):
            c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            up = [z[p] >= lv for p in c]
            leave = [k for k in range(4) if up[k] and not up[k - 3]]
            enter = [k for k in range(4) if not up[k] and up[k - 3]]
            if len(leave) == 2 and sum(z[p] for p in c) < 4 * lv:
                enter = [(k + 3) % 4 for k in leave]
            elif len(leave) == 2:
                enter = [(k + 1) % 4 for k in leave]
            for a, b in zip(leave, enter, strict=True):
                go[frozenset((c[a], c[a - 3]))] = (frozenset((c[b], c[b - 3])), cut(c[a], c[a - 3]))
    out = []
    while go:
        start = e = next(iter(go))
        loop = []
        while e in go:
            e, p = go.pop(e)
            loop.append(p)
        assert e == start
        out.append(loop)
    return out


def joined(parts):
    """One closed path through all loops and back to the first point after each, so that holes stay holes."""
    return [p for q in parts for p in (*q, q[0], parts[0][0])]


ALT = ("Two spectrograms over the time from -75 to 75 milliseconds and the frequency from 0 to 220 hertz. Left, long "
       "window: two narrow horizontal bands at 100 and 120 hertz, and wide faint spots around the time 0 near 0, 100 "
       "and 200 hertz. Right, short window: two narrow vertical bands at -5 and 5 milliseconds, and one wide "
       "horizontal band around 110 hertz that fades every 50 milliseconds. A box in the corner of each panel is wide "
       "and low on the left, and narrow and high on the right; both have the same area.")


@figure("c6-tfrq-windows", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def windows(*panels):
    for c, sigma in zip(panels, (0.024, 0.002), strict=True):
        xs, ys = np.linspace(-75, 75, 151), np.linspace(0, 220, 111)
        z = spectrogram(xs[None, :] / 1000, ys[:, None], sigma)
        c.axes(-75, 75, 0, 220, xlabel=r"x\ (\mathrm{ms})", ylabel=r"\xi\ (\mathrm{Hz})", xticks=[-50, 0, 50],
               yticks=[0, 50, 100, 120, 200], over=6, origin=(-75, 0))
        for lv, k in zip(LEVELS, SHARE, strict=True):
            c.path(joined(loops(z, xs, ys, lv)), color=None, closed=True, fill=tint("accent", k), layer=1)
        a, b = 1000 * sigma, 1 / (4 * math.pi * sigma)
        x, y = -72 + a, 217 - b
        c.polygon([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], color="ink", width=0.9)
