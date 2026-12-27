"""N23, Chapter 9, fig:bsfn-zeros. The first four zeros j_{nu,k} as functions of the order nu on (-1, 5].

Each curve is followed from nu = 1/2, where the zeros are k pi, by Newton's method.
"""

import math

from mhb.figlib import FULL, figure


def pair(nu, x):
    t, s, d = 1 / math.gamma(nu + 1), 0.0, 0.0
    for m in range(80):
        s += t
        d += 2 * m * t / x
        t *= -x * x / 4 / ((m + 1) * (nu + m + 1))
    return s, d


def curve(k):
    out = {}
    for step in (0.01, -0.01):
        x, i = k * math.pi, 0
        while True:
            nu = 0.5 + step * i
            if nu > 5.0001 or nu < -0.9951:
                break
            for _ in range(30):
                s, d = pair(nu, x)
                x -= s / d
            out[round(nu, 2)] = x
            i += 1
    return sorted(out.items())


CURVES = [curve(k) for k in range(1, 5)]
AT = [dict(c) for c in CURVES]
assert [round(a[0.0], 4) for a in AT] == [2.4048, 5.5201, 8.6537, 11.7915]
assert all(abs(AT[k][-0.5] - (k + 0.5) * math.pi) < 1e-9 for k in range(4))
assert all(y1 > y0 for c in CURVES for (_, y0), (_, y1) in zip(c, c[1:]))

ALT = ("Four curves above the axis of nu from minus 1 to 5. Each one rises to the right. The lowest one starts at 0 for nu = "
       "minus 1 with a steep rise and ends at 8.8. The other three start at 3.8, 7.0 and 10.2 and end at 12.3, 15.7 and 19.0. "
       "Dots are on the curves at nu = minus one half and one half.")


@figure("n23-bsfn-zeros", size=(FULL * 0.8, 2.9), aspect="auto", alt=ALT)
def zeros(c):
    c.axes(-1, 5, 0, 20.6, xlabel=r"\nu", ylabel="", xticks=[-1, 0, 1, 2, 3, 4, 5], yticks=[5, 10, 15, 20], over=0.12, zero="", origin=(-1, 0))
    c.segment((0, 0), (0, 20), color="muted", width=0.5, dash="dashed")
    for k, data in enumerate(CURVES):
        pts = data[::4] + [data[-1]]
        if k == 0:
            pts = [(-1.0, 0.0)] + [(-1 + e, 2 * math.sqrt(e)) for e in (0.0005, 0.002)] + data[:12] + data[12::4] + [data[-1]]
        c.path(pts, color="series1", width=1.4)
        for nu in (-0.5, 0.5):
            c.point((nu, AT[k][nu]), color="ink", r=1.6)
        c.label((4.2, AT[k][4.2]), rf"j_{{\nu,{k + 1}}}", pos="below right", size="footnotesize", color="series1", gap=3)
