"""N15, Chapter 6, fig:lvpb-oka. The set w = z + 1 in the product of two annuli.

The program draws each piece from the distances r to 0 and s to -1 and checks its size.
"""

import numpy as np

from mhb.figlib import WIDE, figure

LO, HI = 0.75, 1.25


def corner(r, s):
    x = (s ** 2 - r ** 2 - 1) / 2
    return x + 1j * np.sqrt(r ** 2 - x ** 2)


t = np.linspace(LO, HI, 60)
PIECE = np.concatenate([corner(t, LO), corner(HI, t), corner(t[::-1], HI), corner(LO, t[::-1])])
assert np.all(np.abs(PIECE) <= HI + 1e-9) and np.all(np.abs(PIECE + 1) >= LO - 1e-9)
assert np.isclose(PIECE.imag.min(), 0.559, atol=1e-3) and np.isclose(PIECE.imag.max(), 1.146, atol=2e-3)
assert np.isclose(PIECE.real.min(), -1) and np.isclose(PIECE.real.max(), 0)
Z = np.exp(2j * np.pi / 3)
assert np.isclose(Z + 1, np.exp(1j * np.pi / 3))

ALT = ("Two pictures of a plane, each with a ring around 0 between the radii 0.75 and 1.25. Left: two darker pieces "
       "of the ring lie above and below the real axis, left of the imaginary axis. Each one contains a marked point. "
       "Right: the same two pieces, moved to the right by 1, again with the marked points.")


@figure("n15-lvpb-oka", size=(WIDE * 1.05, 2.4), panels=2, alt=ALT)
def oka(a, b):
    q = np.linspace(0, 2 * np.pi, 181)
    ring = np.column_stack([np.cos(q), np.sin(q)])
    for c, move, name in ((a, 0, "z"), (b, 1, "w")):
        c.view(-1.6, 1.85, -1.65, 1.6)
        c.region([*map(tuple, HI * ring), *map(tuple, LO * ring[::-1])], k=0.88)
        c.circle((0, 0), HI, color="muted", width=0.6)
        c.circle((0, 0), LO, color="muted", width=0.6)
        c.path([(-1.5, 0), (1.55, 0)], color="muted", width=0.5, arrow="->")
        c.path([(0, -1.5), (0, 1.5)], color="muted", width=0.5, arrow="->")
        for sign in (1, -1):
            p = PIECE + move
            c.path(np.column_stack([p.real, sign * p.imag]), color="accent", width=0.9, fill="accent!45", closed=True)
            c.point(((Z + move).real, sign * Z.imag), r=2)
        c.label((1.55, 0), name, pos="right", size="footnotesize")
        c.label((0, 0), "0", pos="below right", size="footnotesize")
    a.label((-1.0, 1.0), "Z_+", pos="above left", size="footnotesize", color="accent")
    a.label((-1.0, -1.0), "Z_-", pos="below left", size="footnotesize", color="accent")
    a.caption, b.caption = "the $z$-plane", "the $w$-plane"
