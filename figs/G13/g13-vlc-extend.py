"""G13, Chapter 6, fig:vlc-extend. A morphism from a curve without the point c, and its extension."""

from math import sin

from mhb.figlib import FULL, figure, tint

curve = lambda x: (x, 0.35 * sin(1.7 * x))
image = lambda x: (6.6 + 0.72 * x, 0.15 + 0.55 * sin(2.1 * x + 0.8))
C0, E, N = 0.5, 0.09, 60
part = lambda f, a, b: [f(a + (b - a) * i / N) for i in range(N + 1)]
assert -1.9 < C0 < 1.9 and abs(image(C0 + 1e-6)[1] - image(C0)[1]) < 1e-5


def bezier(pts, t):
    while len(pts) > 1:
        pts = [((1 - t) * p[0] + t * q[0], (1 - t) * p[1] + t * q[1]) for p, q in zip(pts, pts[1:])]
    return pts[0]


ALT = ("Left, a curve C with an open circle at the point c. The part around c is drawn thick and has the label V. An arrow u goes to a "
       "region X on the right, with a curve in it. A dashed arrow goes from c to a filled point on this curve.")


@figure("g13-vlc-extend", size=(FULL, 2.2), alt=ALT)
def extend(c):
    c.curve(part(curve, -1.9, C0 - E), color="ink", width=1.1)
    c.curve(part(curve, C0 + E, 1.9), color="ink", width=1.1)
    c.curve(part(curve, C0 - 0.6, C0 - E), color="accent", width=2.2)
    c.curve(part(curve, C0 + E, C0 + 0.6), color="accent", width=2.2)
    p, q = curve(C0), image(C0)
    c.point(p, color="accent", hollow=True, r=2.8)
    c.label(p, "c", pos="below", gap=8)
    c.label(curve(C0 - 0.6), "V", pos="above", gap=9, color="accent")
    c.label(curve(-1.9), "C", pos="left", gap=6)
    c.rounded_rect(4.8, -1.0, 8.4, 1.3, 0.3, fill=tint("accent", 0.93), color="muted", width=0.6)
    c.curve(part(image, -1.9, 1.9), color="ink", width=1.1)
    c.point(q, color="accent", r=2.8)
    c.label((8.4, 0.15), "X", pos="right", gap=6)
    c.arrow((2.5, -0.55), (4.5, -0.55), color="ink", width=0.9)
    c.label((3.5, -0.55), "u", pos="below", gap=5)
    top = [(p[0] + 0.1, p[1] + 0.17), (1.8, 1.35), (3.6, 1.8), (5.6, 1.6), (q[0] - 0.06, q[1] + 0.17)]
    c.path([bezier(top, i / 40) for i in range(41)], color="accent", width=0.9, dash="dashed", arrow="->")
