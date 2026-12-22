"""C6, Chapter 4, fig:fltr-lms. The distance of the learning filter from the echo path, for three steps.

The input is the noise of examples/C6/lti with the seed 1. (a) The record is only the echo. The program asserts the
distances after 100 steps. (b) White noise of standard deviation 0.1 with the seed 5 is added to the echo."""

import math

import numpy as np

from mhb.figlib import FULL, figure

from _ltis import Ax, noise

ECHO = np.array([0, 0, 0.5, 0, 0, -0.25, 0, 0.125])
N = 1000
X = np.array(noise(1, N))
D = np.convolve(X, ECHO)[:N]
V = 0.1 * np.array(noise(5, N))


def run(d, mu, stop=1e3):
    """The distances after 0, 1, 2, ... steps, up to the first one above stop."""
    h, out = np.zeros(8), [float(np.linalg.norm(ECHO))]
    past = np.concatenate([np.zeros(7), X])
    for n in range(N):
        x = past[n:n + 8][::-1]
        h = h + mu * (d[n] - h @ x) * x
        out.append(float(np.linalg.norm(h - ECHO)))
        if out[-1] > stop:
            break
    return out


CLEAN = [run(D, mu) for mu in (0.02, 0.1, 0.4)]
NOISY = [run(D + V, mu) for mu in (0.02, 0.1)]
assert abs(CLEAN[0][100] - 0.0642) < 5e-5 and abs(CLEAN[1][100] - 5.61e-4) < 5e-7
assert len(CLEAN[2]) < 100
FLOORS = [math.sqrt(sum(v * v for v in r[500:]) / len(r[500:])) for r in NOISY]
print(FLOORS)
assert abs(FLOORS[0] - 0.03) < 0.006 and abs(FLOORS[1] - 0.09) < 0.015, FLOORS

ALT = ("Two plots of a distance on a logarithmic scale against the number of steps. Left: for the step 0.02 the distance "
       "falls to about 0.00002 after 500 steps, for 0.1 it falls to 0.00001 before 200 steps, and for 0.4 it grows out of "
       "the plot. Right: with noise in the record the curve for 0.1 falls fast and stays near 0.09, and the curve for "
       "0.02 falls slowly and stays near 0.03.")
STYLE = [("series1", "0.02"), ("accent", "0.1"), ("series2", "0.4")]


@figure("c6-fltr-lms", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def lms(cs):
    for c, runs, end, lo, hi, cap in ((cs[0], CLEAN, 500, -5, 1, "without noise"), (cs[1], NOISY, 1000, -2, 0.5, "with noise")):
        c.view(-0.5, 2.5, -0.25, 1.65)
        ax = Ax(c, (0, end), (lo, hi), 2.1, 1.45, origin=(0, lo), xlabel="n",
                xticks=[(end / 2, str(end // 2)), (end, str(end))],
                yticks=[(k, f"10^{{{k}}}" if k else "1") for k in range(lo, int(hi) + 1)])
        for r, (col, _) in zip(runs, STYLE):
            pts = []
            for n, v in enumerate(r[:end + 1]):
                y = math.log10(v)
                if y < lo or y > hi:
                    break
                pts.append((n, y))
            ax.curve(pts, color=col, width=0.9)
        c.caption = cap
        if end == 500:
            c.label(ax(330, math.log10(CLEAN[0][330])), "0.02", pos="right", color="series1", size="scriptsize", gap=5)
            c.label(ax(150, math.log10(CLEAN[1][150])), "0.1", pos="right", color="accent", size="scriptsize", gap=5)
            c.label(ax(len(CLEAN[2]) - 5, 0.8), "0.4", pos="right", color="series2", size="scriptsize", gap=5)
        else:
            c.label(ax(900, -1.0), "0.1", pos="above", color="accent", size="scriptsize", gap=8)
            c.label(ax(900, -1.5), "0.02", pos="below", color="series1", size="scriptsize", gap=8)
