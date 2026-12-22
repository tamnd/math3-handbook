"""C6, Chapter 4, fig:fltr-specification. A specification with a response that meets it, and a response to read.

(a) 11 taps for the bands up to 0.4 pi and from 0.6 pi, inside the allowed errors 0.1 and 0.06. (b) 11 taps for the
bands up to 0.3 pi and from 0.5 pi with the errors 0.1 and 0.05. The program checks these errors."""

import numpy as np

from mhb.figlib import FULL, figure

from _fltr import PI, amp, exchange
from _ltis import Ax

HA, DA, _ = exchange(5, ((0, 0.4 * PI, 1.0, 1.0), (0.6 * PI, PI, 0.0, 2.0)))
HB, DB, _ = exchange(5, ((0, 0.3 * PI, 1.0, 1.0), (0.5 * PI, PI, 0.0, 2.0)))
assert DA < 0.1 and DA / 2 < 0.06
assert abs(DB - 0.1014) < 5e-5 and abs(DB / 2 - 0.0507) < 5e-5

ALT = ("Two plots of a gain for the frequencies from 0 to pi. Left: the gain stays in a gray strip around 1 up to the "
       "frequency omega p, falls in the transition band, and stays in a thin gray strip above 0 from omega s on. "
       "Right: a gain with ticks at each tenth of pi and each tenth of the height. It moves between 0.9 and 1.1 up to "
       "0.3 pi and stays below 0.05 from 0.5 pi on.")
W = np.linspace(0, PI, 801)


@figure("c6-fltr-specification", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def specification(cs):
    a, b = cs
    for c in cs:
        c.view(-0.45, 2.5, -0.35, 1.75)
    ax = Ax(a, (0, PI), (0, 1.15), 2.2, 1.5, xticks=[(0.4 * PI, r"\omega_p"), (0.6 * PI, r"\omega_s"), (PI, r"\pi")],
            yticks=[(0.06, ""), (0.9, r"1 - \delta_p"), (1.1, r"1 + \delta_p")], xlabel=r"\omega")
    for x0, x1, y0, y1 in ((0, 0.4 * PI, 0.9, 1.1), (0.6 * PI, PI, 0, 0.06)):
        a.polygon([ax(x0, y0), ax(x1, y0), ax(x1, y1), ax(x0, y1)], fill="muted", opacity=0.25, stroke=None)
    ax.curve(list(zip(W, np.abs(amp(HA, W)))), color="accent", width=1.1)
    a.label(ax(0.8 * PI, 0.06), r"\delta_s", pos="above", size="scriptsize", gap=3)
    a.caption = "a specification"
    ax = Ax(b, (0, PI), (0, 1.15), 2.2, 1.5,
            xticks=[(k * PI / 10, {5: r"\frac{\pi}{2}", 10: r"\pi"}.get(k, "")) for k in range(1, 11)],
            yticks=[(k / 10, {5: "0.5", 10: "1"}.get(k, "")) for k in range(1, 12)], xlabel=r"\omega")
    ax.curve(list(zip(W, np.abs(amp(HB, W)))), color="accent", width=1.1)
    b.caption = "a gain to read"
