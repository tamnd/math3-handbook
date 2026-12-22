"""C6, Chapter 4, fig:fltr-equiripple. The best amplitude with 33 taps for two bands, and its error.

The bands end at 0.45 pi and start at 0.55 pi. The program asserts that the 18 alternating extrema of the error have
equal heights, 0.02128, which is -33.44 dB."""

import numpy as np

from mhb.figlib import FULL, figure

from _fltr import BANDS, PI, amp, attenuation, db, exchange
from _ltis import Ax

H, D, REF = exchange(16)
E = [(1.0 if w < PI / 2 else 0.0) - amp(H, w)[0] for w in REF]
assert len(REF) == 18 and all(abs(abs(e) - D) < 1e-9 for e in E) and all(p * q < 0 for p, q in zip(E, E[1:]))
assert abs(D - 0.02128) < 5e-6 and abs(db(D) + 33.44) < 5e-3 and abs(attenuation(H) - 33.44) < 5e-3
assert abs(H[0]) < 1e-9

ALT = ("Two plots for the frequencies from 0 to pi. Left: the amplitude ripples around 1 up to 0.45 pi, falls, and "
       "ripples around 0 from 0.55 pi on. Right: the error on the two bands at a larger scale. It touches the levels "
       "plus and minus 0.0213 in turn at 18 marked points, nine in each band.")


@figure("c6-fltr-equiripple", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def equiripple(cs):
    a, b = cs
    for c in cs:
        c.view(-0.45, 2.45, -0.25, 1.65)
    ax = Ax(a, (0, PI), (-0.1, 1.1), 2.1, 1.4, xticks=[(PI / 2, r"\frac{\pi}{2}"), (PI, r"\pi")], yticks=[(1, "1")],
            xlabel=r"\omega")
    a.construction(ax(0, 1), ax(0.45 * PI, 1))
    w = np.linspace(0, PI, 801)
    ax.curve(list(zip(w, amp(H, w))), color="series1", width=1.1)
    a.caption = "the amplitude"
    ax = Ax(b, (0, PI), (-0.03, 0.03), 2.1, 1.4, xticks=[(PI / 2, ""), (PI, r"\pi")], xlabel=r"\omega",
            yticks=[(D, "0.0213"), (-D, "-0.0213")])
    for u, v, want, _ in BANDS:
        w = np.linspace(u, v, 501)
        ax.curve(list(zip(w, want - amp(H, w))), color="series1", width=1.1)
        for s in (D, -D):
            b.construction(ax(u, s), ax(v, s))
    for w, e in zip(REF, E):
        b.point(ax(w, e), color="series2", r=1.5)
    b.caption = "the error"
