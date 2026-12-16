"""S24, Chapter 7, fig:plr-roses (04-plr-roses.md).

The roses r = cos k theta for k = 2, 3, 4, 5. The arcs with r >= 0 are in the accent and those with r < 0 in ink. For
even k the whole turn 0 <= theta <= 2 pi is drawn, and the 2k petals do not overlap. For odd k only 0 <= theta <= pi
is drawn, which traces each of the k petals once.
"""
import math

from mhb.figlib import FULL, figure


def pieces(k, t1, n=1200):
    """Runs of points of r = cos k theta on [0, t1], split where r changes sign; each run with the sign of r."""
    out, cur, sgn = [], [], None
    for i in range(n + 1):
        t = t1 * i / n
        r = math.cos(k * t)
        s = r >= 0
        p = (r * math.cos(t), r * math.sin(t))
        if sgn is not None and s != sgn:
            cur.append((0.0, 0.0))
            out.append((sgn, cur))
            cur = [(0.0, 0.0)]
        cur.append(p)
        sgn = s
    out.append((sgn, cur))
    return out


assert len([s for s, _ in pieces(2, 2 * math.pi)]) == 5

ALT = ("Four roses side by side, each inside a unit circle: with 4, 3, 8 and 5 petals. In the roses with 4 and 8 "
       "petals every second petal is drawn darker. In the roses with 3 and 5 petals some petals are darker, and the "
       "petal along the positive x-axis is half light and half dark.")


@figure("s24-plr-roses", size=(FULL, 1.45), panels=4, aspect="equal", alt=ALT)
def roses(*cs):
    for c, k in zip(cs, (2, 3, 4, 5)):
        c.circle((0, 0), 1, color="light", width=0.5)
        c.segment((-1.1, 0), (1.1, 0), color="light", width=0.5)
        c.segment((0, -1.1), (0, 1.1), color="light", width=0.5)
        for s, pts in pieces(k, 2 * math.pi if k % 2 == 0 else math.pi):
            c.curve(pts, color="accent" if s else "ink", width=1.0)
        c.caption = rf"$k = {k}$"
