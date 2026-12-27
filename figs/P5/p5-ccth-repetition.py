"""P5, Chapter 9, fig:ccth-repetition. Rate and error of a bit for repetition codes over the noise 0.1.

The error for r copies is the chance of more than r/2 flips. The vertical axis is logarithmic: the height is
1 + log10(error)/4, so 0.0001 is at the bottom and 1 at the top. The program checks the errors of the chapter.
"""

import math

from mhb.figlib import FULL, figure, tint

NOISE, COPIES = 0.1, (1, 3, 5, 7, 9, 11)
ERROR = [sum(math.comb(r, t) * NOISE**t * (1 - NOISE)**(r - t) for t in range(r // 2 + 1, r + 1)) for r in COPIES]
C = 1 + NOISE * math.log2(NOISE) + (1 - NOISE) * math.log2(1 - NOISE)
assert abs(C - 0.531) < 5e-5 and abs(ERROR[0] - 0.1) < 1e-12 and abs(ERROR[1] - 0.028) < 1e-12
assert all(a > b > 1e-4 for a, b in zip(ERROR, ERROR[1:]))


def height(e):
    return 1 + math.log10(e) / 4


ALT = ("A graph with the rate from 0 to 1 on the horizontal axis and the error of a bit from 0.0001 to 1 on a "
       "logarithmic vertical axis. Six points for 1, 3, 5, 7, 9 and 11 copies lie on a curve. Going from right to "
       "left the error falls from 0.1 at the rate 1 to 0.0003 at the rate 0.09. The strip of all rates below 0.531 is "
       "shaded down to the bottom.")


@figure("p5-ccth-repetition", size=(FULL, 2.3), aspect="auto", alt=ALT)
def repetition(c):
    c.polygon([(0, 0), (C, 0), (C, 1), (0, 1)], fill=tint("accent", 0.85), color=None)
    c.axes(0, 1, 0, 1, xlabel="R", ylabel="", xticks=[0.2, 0.4, C, 0.8, 1], xticklabels=["0.2", "0.4", "0.531", "0.8", "1"],
           yticks=[0, 0.25, 0.5, 0.75, 1], yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], origin=(0, 0),
           over=0.05, zero="")
    pts = [(1 / r, height(e)) for r, e in zip(COPIES, ERROR)]
    c.polyline(pts, color="muted", width=0.6)
    for r, p in zip(COPIES, pts):
        c.point(p, color="ink", r=2)
        c.label(p, str(r), pos="below right" if r > 1 else "below", size="footnotesize", gap=4)
    c.text((C / 2 + 0.06, 0.88), "rates below capacity", size="footnotesize", color="accent")
