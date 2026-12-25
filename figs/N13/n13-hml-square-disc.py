"""N13, Chapter 6, fig:hml-square-disc. The frequencies of a square and of a disc for N = 8.

The square |k_1|, |k_2| <= 8 has 17^2 = 289 points of Z^2, and the disc |k| <= 8 has 197.
"""

import math

from mhb.figlib import FULL, figure

N = 8
SQUARE = [(a, b) for a in range(-N, N + 1) for b in range(-N, N + 1)]
DISC = [(a, b) for a, b in SQUARE if a * a + b * b <= N * N]
assert len(SQUARE) == 289 and len(DISC) == 197

ALT = ("Two panels with dots at the points with integer coordinates. Left: the dots fill a square of 17 by 17 dots. "
       "Right: the dots fill a disc.")


@figure("n13-hml-square-disc", size=(FULL * 0.8, 2.35), panels=2, share=True, alt=ALT)
def frequencies(s, d):
    e = N + 0.5
    s.polygon([(-e, -e), (e, -e), (e, e), (-e, e)], color="accent", width=0.9)
    r = math.sqrt(N * N + 0.5)
    d.polygon([(r * math.cos(2 * math.pi * k / 180), r * math.sin(2 * math.pi * k / 180)) for k in range(180)],
              color="accent", width=0.9)
    for c, pts in ((s, SQUARE), (d, DISC)):
        for p in pts:
            c.point(p, color="ink", r=0.9)
    s.caption = r"$|k_1|, |k_2| \le 8$: $289$ points"
    d.caption = r"$|k| \le 8$: $197$ points"
