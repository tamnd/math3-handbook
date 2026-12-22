"""C6, Chapter 4, fig:fltr-gibbs. The amplitude of the ideal low-pass filter cut to 21, 101 and 401 taps.

The cutoff is pi/2. The program asserts the largest values 1.0912, 1.0896 and 1.0895."""

import numpy as np

from mhb.figlib import FULL, figure

from _fltr import PI, amp, ideal
from _ltis import Ax

W = np.linspace(0, PI, 1201)
FINE = np.linspace(0.38 * PI, 0.5 * PI, 6001)
DATA = []
for taps, want in ((21, 1.0912), (101, 1.0896), (401, 1.0895)):
    h = ideal(taps - 1, PI / 2)
    y = amp(h, FINE)
    assert abs(y.max() - want) < 5e-5, y.max()
    DATA.append((taps, h, FINE[y.argmax()], y.max()))

ALT = ("Three plots of an amplitude from 0 to pi that falls from 1 to 0 at pi/2. With 21 taps it swings in wide waves "
       "around 1 and 0. With 101 and 401 taps the waves are narrower and crowd at the jump. The highest value stays "
       "near 1.09 in all three plots.")


@figure("c6-fltr-gibbs", size=(FULL, 1.75), panels=3, aspect="auto", share=False, alt=ALT)
def gibbs(cs):
    for c, (taps, h, w, peak) in zip(cs, DATA):
        c.view(-0.25, 1.65, -0.3, 1.35)
        ax = Ax(c, (0, PI), (-0.12, 1.12), 1.4, 1.2, xticks=[(PI / 2, ""), (PI, r"\pi")],
                yticks=[(1, "1")], xlabel=r"\omega")
        c.construction(ax(0, 1), ax(PI / 2, 1))
        ws = np.unique(np.concatenate([W, np.linspace(0.46 * PI, 0.54 * PI, 400)]))
        ax.curve(list(zip(ws, amp(h, ws))), color="accent", width=0.8)
        c.point(ax(w, peak), r=1.3)
        c.label(ax(w, peak), f"{peak:.4f}", pos="above", size="scriptsize", gap=2.5)
        c.label(ax(PI / 2, -0.12), r"\frac{\pi}{2}", pos="below", size="scriptsize", gap=1)
        c.caption = f"{taps} taps"
