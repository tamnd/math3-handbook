"""G6, Chapter 10, fig:fuch-pants. A surface of genus 2 and its two pairs of pants.

The surface is symmetric in a horizontal plane. This plane cuts it along the three curves l_1, l_2, l_3, one on each side of the holes and
one between them. In (b) the two parts are moved apart. The arrows show the three angles by which one part can be turned.
"""

import math

from mhb.figlib import FULL, figure

AX, BX, CX = 0.95, 0.72, 0.8
RX, RY = 0.36, 0.24
CUFFS = [(-CX - AX, -CX - RX), (-CX + RX, CX - RX), (CX + RX, CX + AX)]
T0 = math.acos(-CX / AX)


def arch(sign):
    """The outline of the upper half (sign 1) or the lower half, from the right to the left."""
    pts = [(CX + AX * math.cos(t), BX * math.sin(t)) for t in (T0 * k / 60 for k in range(61))]
    pts += [(-x, y) for x, y in reversed(pts)]
    return [(x, sign * y) for x, y in pts]


def hole(cx, sign):
    return [(cx - RX * math.cos(t), sign * RY * math.sin(t)) for t in (math.pi * k / 40 for k in range(41))]


def cuff(k, sign, y=0.0):
    p, q = CUFFS[k]
    return [((p + q) / 2 - (q - p) / 2 * math.cos(t), y + sign * 0.075 * math.sin(t)) for t in (math.pi * n / 40 for n in range(41))]


ALT = ("(a) A surface with two holes. Three closed curves l 1, l 2, l 3 go round it at the left of the holes, between them and at the "
       "right. (b) The upper and the lower half are apart. Each has three round openings, and an arrow between each pair of openings "
       "shows a turn.")


@figure("g6-fuch-pants", size=(FULL * 0.95, 2.1), panels=2, alt=ALT)
def plot(a, b):
    for c, d in ((a, 0.0), (b, 0.4)):
        c.view(-1.85, 1.85, -1.2, 1.2)
        for s in (1, -1):
            up = lambda pts: [(x, y + s * d) for x, y in pts]
            low = []
            for cx in (-CX, CX):
                low += hole(cx, s)
            c.region(up(arch(s) + low), color="muted", k=0.85)
            c.path(up(arch(s)), color="ink", width=0.9)
            for cx in (-CX, CX):
                c.path(up(hole(cx, s)), color="ink", width=0.9)
            if d:
                for k in range(3):
                    c.region(cuff(k, 1, s * d) + cuff(k, -1, s * d)[::-1], color="muted", k=0.7 if s < 0 else 0.85)
    for k in range(3):
        a.path(cuff(k, -1), color="accent", width=1.2)
        a.path(cuff(k, 1), color="accent", width=0.9, dash="dashed")
        x = sum(CUFFS[k]) / 2
        a.label((x, -0.075), rf"\ell_{k + 1}", pos="below", color="accent", gap=3)
        b.path(cuff(k, -1, 0.4), color="accent", width=1.2)
        b.path(cuff(k, 1, 0.4), color="accent", width=0.9, dash="dashed")
        b.path(cuff(k, -1, -0.4), color="accent", width=1.2)
        b.path(cuff(k, 1, -0.4), color="accent", width=1.2)
        b.path([(x + 0.05 * n, 0.06 * (n / 5) ** 2 - 0.04) for n in range(-5, 6)],
               color="ink", width=0.9, arrow="->")
