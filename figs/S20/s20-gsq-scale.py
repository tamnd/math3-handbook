"""S20, Chapter 4, fig:gsq-scale (05-gsq-uses.md).

The 13 frequencies 220 * 2^(k/12), k = 0 to 12, as dots on a line from 200 Hz to 450 Hz. The first gap is about
13.1 Hz and the last about 24.7 Hz. A hollow mark above the line at 330 Hz is 3/2 * 220, just right of the dot for
k = 7 (329.6 Hz).
"""
from mhb.figlib import FULL, figure

F = [220 * 2 ** (k / 12) for k in range(13)]
assert abs(F[12] - 440) < 1e-9 and abs(F[7] - 329.63) < 0.01 and F[7] < 330 < F[8]
G = [b - a for a, b in zip(F, F[1:])]
assert abs(G[0] - 13.08) < 0.01 and abs(G[-1] - 24.70) < 0.01 and all(b > a for a, b in zip(G, G[1:]))


@figure("s20-gsq-scale", size=(FULL, 1.25), aspect="auto", alt="A line from 200 to 450 hertz with 13 dots from 220 to 440. The gaps between the dots grow from left to right. The dots are numbered 0 to 12 above. A hollow mark above the line at 330 sits just to the right of dot 7.")
def scale(c):
    c.number_line(200, 450, 10, every=5, size="scriptsize")
    for k, f in enumerate(F):
        c.point((f, 0), color="accent", r=2.2)
        c.label((f, 0.05), str(k), pos="above", size="tiny")
    c.point((330, 0.42), color="ink", hollow=True, r=2.4)
    c.segment((330, 0.36), (330, 0.08), color="ink", width=0.4, dash="dotted")
    c.label((330, 0.42), "\\tfrac32 \\cdot 220 = 330", pos="right", size="scriptsize")
