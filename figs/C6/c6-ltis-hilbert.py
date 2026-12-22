"""C6, Chapter 1, fig:ltis-hilbert. The discrete Hilbert filter h[n] = 2/(pi n) for odd n, cut to |n| <= N.

Its transform is -i times the sum of 4 sin(n omega)/(pi n) over the odd n from 1 to N. The program checks the largest
values 1.1793 for N = 31 and 1.1790 for N = 127, and the sums 3.0152 and 3.8976 of |h[n]|."""

import math

from mhb.figlib import FULL, figure

from _ltis import Ax

PI = math.pi


def gain(n_max, w):
    """i times the transform of the filter cut at n_max."""
    return sum(4 * math.sin(n * w) / (PI * n) for n in range(1, n_max + 1, 2))


for n_max, top, l1 in ((31, 1.1793, 3.0152), (127, 1.1790, 3.8976)):
    peak = max(gain(n_max, PI * i / 20000) for i in range(2001))
    assert abs(peak - top) < 1e-4 and abs(sum(4 / (PI * n) for n in range(1, n_max + 1, 2)) - l1) < 1e-4

ALT = ("Two plots. The taps are 0 for even n and 2/(pi n) for odd n, so they are odd in n and fall slowly on both "
       "sides. The second plot shows two waves near the value -1 for negative and 1 for positive frequencies. The "
       "curve for N = 127 jumps more steeply at 0 than the curve for N = 31, and both rise to about 1.18 next to the "
       "jump.")


@figure("c6-ltis-hilbert", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def hilbert(cs):
    a, b = cs
    for c in cs:
        c.view(-0.05, 2.6, -0.02, 1.65)
    ax = Ax(a, (-16, 16), (-0.75, 0.75), 2.35, 1.4, xticks=[(-10, ""), (10, "")], xlabel="n",
            yticks=[(-0.5, ""), (0.5, "")])
    for t in (-10, 10):
        a.label(ax(t, 0.06), str(t), pos="above", size="scriptsize", gap=5)
    a.label(ax(0, 0.5), "0.5", pos="left", size="scriptsize", gap=4)
    ax.stems([(n, 2 / (PI * n) if n % 2 else 0) for n in range(-15, 16)], r=1.2)
    a.caption = "the taps $h[n]$"
    ax = Ax(b, (-PI, PI), (-1.3, 1.3), 2.35, 1.4, xticks=[(-PI, ""), (PI, "")], xlabel=r"\omega",
            yticks=[(-1, ""), (1, "")])
    b.label(ax(-PI, 0), r"-\pi", pos="above", size="scriptsize", gap=4)
    b.label(ax(PI, 0), r"\pi", pos="below", size="scriptsize", gap=4)
    b.label(ax(0, 1), "1", pos="left", size="scriptsize", gap=4)
    b.label(ax(0, -1), "-1", pos="right", size="scriptsize", gap=4)
    ax.curve([(PI * i / 1500, gain(127, PI * i / 1500)) for i in range(-1500, 1501)], color="series2", width=0.6)
    ax.curve([(PI * i / 600, gain(31, PI * i / 600)) for i in range(-600, 601)], color="series1", width=1.0)
    b.label(ax(1.35, 0.55), "N=31", pos="center", color="series1", size="scriptsize")
    b.label(ax(1.35, 0.3), "N=127", pos="center", color="series2", size="scriptsize")
    b.caption = r"$i\,\hat h_N(\omega)$"
