"""C6, Chapter 6, fig:tfrq-whistles. A rising whistle and the same whistle backwards.

The rising whistle is cos(2 pi (500 t + 500 t^2)) for 0 <= t < 1, sampled 8000 times a second. The left panels show the first
20 milliseconds. The program checks that
the moduli of the two discrete transforms are equal, and that the strongest frequency of the pieces of 256 samples
(Hann window) with the middles 0.266, 0.516 and 0.766 s is 781.25, 1031.25 and 1281.25 Hz for the rising whistle and
1218.75, 968.75 and 718.75 Hz for the falling one.
"""

import numpy as np

from mhb.figlib import FULL, figure

R, L = 8000, 256
T = np.arange(R) / R


def whistle(t):
    return np.cos(2 * np.pi * (500 * t + 500 * t ** 2))


UP = whistle(T)
DOWN = UP[::-1]
MU, MD = np.abs(np.fft.rfft(UP)), np.abs(np.fft.rfft(DOWN))
assert np.max(np.abs(MU - MD)) < 1e-8
HANN = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(L) / L)


def strongest(x, m):
    """The strongest frequency of the piece that starts at the sample m."""
    return float(np.argmax(np.abs(np.fft.rfft(x[m:m + L] * HANN)))) * R / L


assert [strongest(UP, m) for m in (2000, 4000, 6000)] == [781.25, 1031.25, 1281.25]
assert [strongest(DOWN, m) for m in (2000, 4000, 6000)] == [1218.75, 968.75, 718.75]
STARTS = range(0, R - L + 1, L)

ALT = ("Two rows of three panels. Top row, the rising whistle: slow waves in the first 20 milliseconds, a transform with "
       "large moduli only between 500 and 1500 hertz, and points that rise from 500 to 1500 hertz in one second. "
       "Bottom row, the whistle backwards: faster waves, the same moduli, and points that fall from 1500 to 500 hertz.")


def row(wave, spec, notes, sound, x, mod):
    wave.axes(0, 20, -4, 4, xlabel=r"t\ (\mathrm{ms})", ylabel="", xticks=[0, 10, 20], yticks=[-4, 0, 4],
              yticklabels=["-1", "0", "1"], over=1, origin=(0, -4))
    wave.polyline([(t / 40, 4 * sound(t / 40000)) for t in range(801)], color="accent", width=0.7)
    spec.axes(0, 2, 0, 1.5, xlabel=r"\xi\ (\mathrm{kHz})", ylabel="", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 1],
              yticklabels=["0", "100"], xticklabels=["0", r"\tfrac12", "1", r"\tfrac32", "2"], over=0.12)
    spec.polyline([(k / 1000, mod[k] / 100) for k in range(0, 2001, 4)], color="accent", width=0.8)
    notes.axes(0, 1, 0, 2, xlabel=r"t\ (\mathrm{s})", ylabel=r"\xi\ (\mathrm{kHz})", xticks=[0, 0.5, 1],
               yticks=[0, 1, 2], xticklabels=["0", r"\tfrac12", "1"], over=0.08)
    for m in STARTS:
        notes.point(((m + L / 2) / R, strongest(x, m) / 1000), color="accent", r=1.0)


@figure("c6-tfrq-whistles", size=(FULL * 0.95, 2.7), panels=6, cols=3, share=False, aspect="auto", alt=ALT)
def whistles(a, b, c, d, e, f):
    row(a, b, c, whistle, UP, MU)
    row(d, e, f, lambda t: whistle(1 - t), DOWN, MD)
