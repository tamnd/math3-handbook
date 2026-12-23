"""G17, Chapter 1, fig:wmet-bs.

A part of one sheet of the Cayley graph of BS(1, 2) as the group of the maps u -> 2^k u + d. The element (k, d) stands
at the height k above d, for k from 0 to 4 and d in 2^k Z from 0 to 16. Right multiplication by a adds 2^k to d, and by
t adds 1 to k. The heavy path reads t^4 a t^-4 and ends at a^16.
"""

from mhb.figlib import FULL, figure

TOP, WIDTH, RISE = 4, 16, 1.35


def mul(g, h):
    """The map g after h, for (k, d) = (u -> 2^k u + d)."""
    return g[0] + h[0], g[1] + 2 ** g[0] * h[1]


A, T, TINV = (0, 1), (1, 0), (-1, 0)
assert mul(T, TINV) == (0, 0) and mul(mul(T, A), TINV) == mul(A, A)
SHEET = [(k, d) for k in range(TOP + 1) for d in range(0, WIDTH + 1, 2 ** k)]
WAY = [(0, 0)]
for s in [T] * 4 + [A] + [TINV] * 4:
    WAY.append(mul(WAY[-1], s))
assert WAY[-1] == (0, 16) and len(WAY) - 1 == 9 and all(g in SHEET for g in WAY)

ALT = ("A pattern of bricks. The bottom line has 16 short edges, the line above it 8 edges of double length, then 4, 2 "
       "and 1. Vertical edges join each line to the next. A heavy path goes up at the left border, along the one long "
       "edge at the top, and down at the right border.")


def at(g):
    return g[1], RISE * g[0]


@figure("g17-wmet-bs", size=(FULL, 2.4), alt=ALT)
def sheet(c):
    for g in SHEET:
        for s in (A, T):
            h = mul(g, s)
            if h in SHEET:
                c.path([at(g), at(h)], color="muted", width=0.7)
    c.path([at(g) for g in WAY], color="accent", width=1.9)
    for g in SHEET:
        c.point(at(g), r=1.8, color="accent" if g in WAY else "ink")
    c.label(at((0, 0)), "1", pos="below", gap=4.0)
    c.label(at((0, 1)), "a", pos="below", gap=4.0)
    c.label(at((0, 2)), "a^2", pos="below", gap=4.0)
    c.label(at((0, 16)), "a^{16}", pos="below", gap=4.0)
    c.label(at((1, 0)), "t", pos="left", gap=4.0)
    c.label(at((4, 0)), "t^4", pos="left", gap=4.0)
    c.label(at((4, 16)), "t^4a", pos="right", gap=4.0)
    c.label((8, RISE * 4), "a", pos="above", gap=3.5, color="accent")
