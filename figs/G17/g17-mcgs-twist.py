r"""G17, Chapter 10, fig:mcgs-twist.

A tube with the points (x, sin(phi), cos(phi)), |x| <= L. The last coordinate points to the reader, and the parallel projection
(x, y, z) -> (x + E z, y) shows the points with cos(phi) > 0. The outer side of the tube is the side that we look at. A walker who
goes to the right on the visible side has his left hand up, where phi grows. So the left twist is phi -> phi + 2 pi t for x from left to right.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

L, E, BAND = 1.75, 0.3, 0.95
UP, DOWN = 0.42, -0.42                 # the angles of the two strands


def page(x, phi):
    return (x + E * math.cos(phi), math.sin(phi))


def turn(x):
    """The left twist in the band |x| <= BAND: how far phi grows, with no corner at the ends of the band."""
    t = min(1.0, max(0.0, (x + BAND) / (2 * BAND)))
    return 2 * math.pi * t * t * (3 - 2 * t)


def draw(c, f, color, width, n=600):
    """Draw the curve s -> f(s) = (x, phi), 0 <= s <= 1, solid where it is visible and dashed where it is hidden."""
    pts = [f(i / n) for i in range(n + 1)]
    run, seen = [pts[0]], math.cos(pts[0][1]) >= 0
    for p in pts[1:]:
        now = math.cos(p[1]) >= 0
        run.append(p)
        if now != seen or p is pts[-1]:
            c.path([page(*q) for q in run], color=color, width=width if seen else 0.8 * width, dash="solid" if seen else "dashed")
            run, seen = [p], now


ALT = ("Two pictures of a horizontal tube with the closed curve a around its middle. Left: two strands of a curve c run straight along "
       "the visible side, the upper one to the right and the lower one to the left. Right: the upper strand turns up at a, runs once "
       "around the tube, and goes on to the right. The lower strand turns down at a, runs once around, and goes on to the left.")


def tube(c):
    side = [page(-L, p) for p in np.linspace(math.pi / 2, 3 * math.pi / 2, 40)]
    front = [page(L, p) for p in np.linspace(-math.pi / 2, math.pi / 2, 40)]
    c.path(side + front, color=None, closed=True, fill=tint("ink", 0.92))
    c.path([page(-L, p) for p in np.linspace(0, 2 * math.pi, 80)], color="ink", width=0.9, closed=True, fill=tint("ink", 0.85))
    for s in (1, -1):
        c.path([(-L, s), (L, s)], color="ink", width=0.9)
    c.path(front, color="ink", width=0.9)
    c.path([page(L, p) for p in np.linspace(math.pi / 2, 3 * math.pi / 2, 40)], color="muted", width=0.6, dash="dashed")
    draw(c, lambda s: (0.0, -math.pi / 2 + 2 * math.pi * s), "accent", 1.3)


def head(c, x, phi, way):
    c.path([page(x, phi), page(x + 0.2 * way, phi)], color="ink", width=1.2, arrow="->")


@figure("g17-mcgs-twist", size=(FULL, 1.75), panels=2, share=True, alt=ALT)
def twist(l, r):
    for c in (l, r):
        c.view(-L - 0.45, L + 0.45, -1.35, 1.2)
        tube(c)
        c.label((0, -1), "a", pos="below", color="accent")
    for phi in (UP, DOWN):
        draw(l, lambda s: (-L + 2 * L * s, phi), "ink", 1.2)
        draw(r, lambda s: (-L + 2 * L * s, phi + turn(-L + 2 * L * s)), "ink", 1.2)
        way = 1 if phi == UP else -1
        head(l, 0.75 * way, phi, way)
        head(r, 1.28 * way, phi, way)
        head(r, -1.45 * way, phi, way)
    l.label(page(-0.9, UP), "c", pos="above")
    r.label(page(-1.35, UP), "T_a(c)", pos="above", size="footnotesize")
