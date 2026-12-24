"""N20, Chapter 6, fig:fper-field. A field on the square with |X| <= 1 whose flux is nearly the perimeter.

X = (f(x) g(y), f(y) g(x)) with delta = 0.3. The program checks |X| <= 1 on a fine grid and the flux 8 - 4 delta through the four
sides, by the integral of div X over the square.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

D = 0.3


def f(t):
    s = np.abs(t)
    return np.sign(t) * np.clip(np.minimum((s - (1 - D)) / D, (1 + D - s) / D), 0, 1)


def g(t):
    return np.clip((1 - np.abs(t)) / D, 0, 1)


N = 1200
MID = -1 + (np.arange(N) + 0.5) * 2 / N
XX, YY = np.meshgrid(MID, MID, indexing="ij")
assert np.hypot(f(XX) * g(YY), f(YY) * g(XX)).max() <= 1 + 1e-12
WIDE = np.linspace(-1.6, 1.6, 801)
WX, WY = np.meshgrid(WIDE, WIDE, indexing="ij")
assert np.hypot(f(WX) * g(WY), f(WY) * g(WX)).max() <= 1 + 1e-12
FACE = -1 + np.arange(N + 1) * 2 / N
DIV = ((f(FACE[1:]) - f(FACE[:-1]))[:, None] * g(MID)[None, :] + (f(FACE[1:]) - f(FACE[:-1]))[None, :] * g(MID)[:, None]) * (2 / N)
assert abs(DIV.sum() - (8 - 4 * D)) < 1e-6 and abs(8 - 4 * D - 6.8) < 1e-12
ALT = ("In (a) a square with small arrows. Near the middle of each side the arrows point out of the square at right angles and have "
       "the length 1 on the side. In the corners and in the large inner square there are no arrows. In (b) the graph of X times "
       "nu along the right side: it is 1 except near the two ends, where it falls linearly to 0.")


@figure("n20-fper-field", size=(FULL * 0.95, 2.5), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def draw(a, b):
    a.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], closed=True, color="ink", width=1.0, fill=tint("accent", 0.88), layer=1)
    h = 1 - D
    a.path([(-h, -h), (h, -h), (h, h), (-h, h)], closed=True, color="muted", width=0.4, dash="dashed")
    side = np.linspace(-0.9, 0.9, 13)
    for t in side:
        for s in (0.85, 1.0):
            v = 0.24 * float(f(np.array(s)) * g(np.array(t)))
            if v > 0.02:
                for p, d in (((s, t), (v, 0)), ((-s, t), (-v, 0)), ((t, s), (0, v)), ((t, -s), (0, -v))):
                    a.vector(p, d, color="accent", width=0.7)
    a.label((0, 0), "X = 0", pos="center")
    b.aspect = "auto"
    b.axes(-1, 1, 0, 1, xlabel="y", ylabel=r"X \cdot \nu", xticks=[-1, 1], yticks=(), over=0.15)
    t = np.array([-1, -h, h, 1])
    b.path(np.stack([t, g(t)], axis=1), color="accent", width=1.4)
    b.segment((h, 0), (h, 1), color="muted", width=0.5, dash="dashed")
    b.label((0, 1), "1", pos="above right")
    b.label((h, 0), r"1 - \delta", pos="below", gap=3)
