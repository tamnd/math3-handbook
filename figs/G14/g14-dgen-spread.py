"""G14, Chapter 11, fig:dgen-spread. A model of y^2 = x^3 + x + 1 over the primes that do not divide 62."""

import numpy as np

from mhb.figlib import FULL, figure, tint

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
DISC = -16 * (4 * 1**3 + 27 * 1**2)
REMOVED = [p for p in PRIMES if DISC % p == 0]
assert DISC == -496 and REMOVED == [2, 31]
LIFT = 5

W, LOW, Y0, Y1 = 0.78, -0.75, 0.0, 1.75
ALT = ("A horizontal line with the primes from 2 to 37 and, after a gap, the generic point at the right end. The points 2 and 31 are hollow and "
       "have nothing above them. Above each other prime stands an oval, the fibre. Around the oval above 5 is a wider frame, "
       "the lift over Z/25. Above the generic point stands an oval with the label X.")


def oval(c, x, **kw):
    t = np.linspace(0, 2 * np.pi, 61)[:-1]
    ym, b = (Y0 + Y1) / 2, (Y1 - Y0) / 2
    c.path(np.stack([x + 0.17 * np.cos(t), ym + b * np.sin(t)], axis=1), closed=True, **kw)


@figure("g14-dgen-spread", size=(FULL, 2.2), alt=ALT)
def spread(c):
    end = W * len(PRIMES)
    c.segment((-0.5, LOW), (end - 0.3, LOW), color="ink", width=1.0)
    c.segment((end - 0.3, LOW), (end + 1.1, LOW), color="ink", width=1.0, dash="dotted")
    for i, p in enumerate(PRIMES):
        x = W * i
        if p == LIFT:
            c.path([(x - 0.31, Y0 - 0.17), (x + 0.31, Y0 - 0.17), (x + 0.31, Y1 + 0.17), (x - 0.31, Y1 + 0.17)], color="accent", width=1.1,
                   closed=True, fill=tint("accent", 0.8), layer=1)
            c.text((x + 0.08, Y1 + 0.42), "lift over", pos="left", size="footnotesize", color="accent")
            c.label((x + 0.08, Y1 + 0.42), r"\mathbb{Z}/25", pos="right", size="footnotesize", color="accent")
        if p not in REMOVED:
            oval(c, x, color="ink", width=0.9, fill=tint("muted", 0.75), layer=2)
        c.point((x, LOW), color="muted" if p in REMOVED else "ink", hollow=p in REMOVED, r=2.6)
        c.label((x, LOW), str(p), pos="below", size="footnotesize", gap=6, color="muted" if p in REMOVED else "ink")
    oval(c, end + 1.1, color="ink", width=0.9, fill=tint("muted", 0.75), layer=2)
    c.label((end + 1.1, Y1 + 0.2), "X", pos="above", size="small")
    c.point((end + 1.1, LOW), color="ink", r=2.6)
    c.label((end + 1.1, LOW), r"\eta", pos="below", size="footnotesize", gap=6)
    c.label((-0.5, LOW), r"\operatorname{Spec}\mathbb{Z}", pos="left", size="footnotesize", gap=5)
    c.label((-0.5, (Y0 + Y1) / 2), "X_R", pos="left", size="footnotesize", gap=5)
