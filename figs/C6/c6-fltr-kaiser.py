"""C6, Chapter 4, fig:fltr-kaiser. The gain in decibels of 75 taps with and without the window of Kaiser.

The cutoff is pi/2 and beta = 5.65326. The program asserts the attenuations 59.62 dB and 26.23 dB outside the
transition band from 0.45 pi to 0.55 pi."""

import numpy as np

from mhb.figlib import FULL, figure

from _fltr import PI, amp, attenuation, ideal, kaiser, kaiser_beta
from _ltis import Ax

BETA = kaiser_beta(60)
H, R = kaiser(74, BETA, PI / 2), ideal(74, PI / 2)
assert abs(BETA - 5.65326) < 1e-9
assert abs(attenuation(H) - 59.62) < 5e-3 and abs(attenuation(R) - 26.23) < 5e-3
FLOOR = -90
W = np.linspace(0, PI, 2401)

ALT = ("Two plots. Left: the 75 values of the window, a symmetric bell from 0.02 at the ends to 1 in the middle. "
       "Right: two gains in decibels. Without the window the gain in the stopband has narrow dips, and its peaks "
       "fall from above -30 to about -42. With the window it lies below -59 decibels, and the fall near pi/2 is "
       "wider.")


@figure("c6-fltr-kaiser", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def draw(cs):
    a, b = cs
    for c in cs:
        c.view(-0.4, 2.45, -0.25, 1.75)
    ax = Ax(a, (0, 76), (0, 1), 2.1, 1.45, xticks=[(37, "37"), (74, "74")], yticks=[(0.5, "0.5"), (1, "1")], xlabel="n")
    t = 2 * np.arange(75) / 74 - 1
    win = np.i0(BETA * np.sqrt(np.maximum(0, 1 - t * t))) / np.i0(BETA)
    for n, v in enumerate(win):
        a.point(ax(n, v), color="series1", r=0.9)
    a.caption = "the window"
    ax = Ax(b, (0, PI), (FLOOR, 5), 2.1, 1.45, xticks=[(PI / 2, ""), (PI, "")], xlabel=r"\omega",
            yticks=[(-80, "-80"), (-60, "-60"), (-40, "-40"), (-20, "-20"), (0, "0")])
    for x, s in ((PI / 2, r"\frac{\pi}{2}"), (PI, r"\pi")):
        b.label((ax(x, 0)[0], ax(0, 0)[1]), s, pos="above", size="scriptsize", gap=3)
    for h, col, dash, width in ((R, "series2", "dotted", 0.9), (H, "series1", "solid", 0.9)):
        y = 20 * np.log10(np.maximum(np.abs(amp(h, W)), 1e-9))
        ax.curve(list(zip(W, np.maximum(y, FLOOR))), color=col, dash=dash, width=width)
    b.construction(ax(0.55 * PI, -59.62), ax(PI, -59.62))
    b.caption = r"the gains in dB"
