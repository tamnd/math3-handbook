r"""G17, Chapter 10, fig:mcgs-bigon.

a and b are ellipses that cross in four points. In the middle the right end of a is drawn back into b. The dots are marked points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

W, H = 1.5, 0.62          # the half axes of a; b has them exchanged
N = 720
T = np.linspace(0, 2 * math.pi, N, endpoint=False)
A = np.stack([W * np.cos(T), H * np.sin(T)], axis=1)
B = np.stack([H * np.cos(T), W * np.sin(T)], axis=1)
# the right half of a drawn back: x = 1.5 cos t becomes 0.3 cos t for cos t > 0
A2 = np.stack([np.where(np.cos(T) > 0, 0.3, W) * np.cos(T), H * np.sin(T)], axis=1)


def in_b(p):
    return (p[0] / H) ** 2 + (p[1] / W) ** 2 < 1


def crossings(curve):
    side = [in_b(p) for p in curve]
    return sum(side[i] != side[i - 1] for i in range(len(side)))


assert crossings(A) == 4 and crossings(A2) == 2
X = W * H / math.hypot(W, H)      # the crossings are (+-X, +-X)
MARKS = [(-1.05, 0), (0, 1.05), (0, -1.05), (-0.22, 0), (1.35, 1.1)]
assert not any(p[0] > X and (p[0] / W) ** 2 + (p[1] / H) ** 2 < 1 for p in MARKS)

ALT = ("Three pictures. Left: a wide closed curve a and a tall closed curve b cross in four points; the right end of a, outside b, "
       "is shaded and has no marked point inside. Middle: the right end of a is drawn back into b, and two crossings are left. Right: "
       "two arcs a and b cross twice, and the disc between them contains a marked point p.")


@figure("g17-mcgs-bigon", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def bigon(l, m, r):
    for c in (l, m, r):
        c.view(-1.75, 1.75, -1.75, 1.75)
    t0 = math.atan2(X / H, X / W)
    s = np.linspace(-t0, t0, 60)
    outer = [(W * math.cos(t), H * math.sin(t)) for t in s]
    t1 = math.atan2(X / W, X / H)
    inner = [(H * math.cos(t), W * math.sin(t)) for t in np.linspace(t1, -t1, 60)]
    l.region(outer + inner, k=0.7)
    for c, a in ((l, A), (m, A2)):
        c.path(a, color="accent", width=1.3, closed=True)
        c.path(B, color="ink", width=1.1, closed=True)
        for p in MARKS:
            c.point(p, r=1.5)
        c.label((-W, 0), "a", pos="left", color="accent")
        c.label((H * math.cos(-0.9), W * math.sin(-0.9)), "b", pos="right")
    x = np.linspace(-1.5, 1.5, 80)
    r.path(np.stack([x, 0.75 - 0.75 * x**2], axis=1), color="accent", width=1.3)
    r.path(np.stack([x, -0.75 + 0.75 * x**2], axis=1), color="ink", width=1.1)
    r.point((0, 0), "p", pos="right", r=1.5)
    r.label((0, 0.75), "a", pos="above", color="accent")
    r.label((0, -0.75), "b", pos="below")
