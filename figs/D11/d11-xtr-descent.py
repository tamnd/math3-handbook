"""D11, Chapter 4, fig:xtr-descent. The descent of IMO 1988, Problem 6, for k = 4, on the hyperbola.

The pairs (a, b) with a^2 + b^2 = k(ab + 1) lie on a hyperbola, symmetric in the line a = b. A jump keeps b and
replaces a by the other root a' = kb - a = (b^2 - k)/a. The method: the program starts at (30, 8), checks that each
point lies on the curve a^2 + b^2 - 4ab = 4, makes the jumps (30, 8) to (2, 8), swaps to (8, 2), jumps to (0, 2),
and checks that k = 4 is the square of the last b, 2.
"""

import math

from mhb.figlib import FULL, figure

K = 4


def on(a, b):
    return a * a + b * b == K * (a * b + 1)


CHAIN = [(30, 8)]
while CHAIN[-1][0] > 0:
    a, b = CHAIN[-1]
    a2 = K * b - a
    assert a2 * a == b * b - K and 0 <= a2 < b
    CHAIN.append((a2, b))
    if a2 > 0:
        CHAIN.append((b, a2))
assert CHAIN == [(30, 8), (2, 8), (8, 2), (0, 2)] and all(on(a, b) for a, b in CHAIN)
assert K == CHAIN[-1][1] ** 2

ALT = ("Axes a and b from 0 to 32 with the diagonal a = b dashed. Two curves, the branches of the hyperbola "
       "a^2 + b^2 = 4ab + 4, leave the axes at (2, 0) and (0, 2) and rise on either side of the diagonal. A "
       "horizontal arrow goes from (30, 8) left to (2, 8), a dashed arrow reflects (2, 8) to (8, 2) across the "
       "diagonal, and a second horizontal arrow goes from (8, 2) to (0, 2).")

U = 0.085
TOP = 32


@figure("d11-xtr-descent", size=(FULL, 2.9), alt=ALT)
def descent(c):
    s = lambda a, b: (a * U, b * U)
    c.arrow(s(0, 0), s(TOP + 1, 0), color="ink", width=0.6)
    c.arrow(s(0, 0), s(0, TOP + 1), color="ink", width=0.6)
    c.label(s(TOP + 1, 0), "a", pos="right", size="footnotesize")
    c.label(s(0, TOP + 1), "b", pos="above", size="footnotesize")
    c.segment(s(0, 0), s(TOP, TOP), color="muted", width=0.5, dash="dashed")
    up, down = [], []
    y = 0.0
    while True:
        x = 2 * y + math.sqrt(3 * y * y + K)
        if x > TOP:
            break
        up.append(s(x, y))
        down.append(s(y, x))
        y += 0.05
    c.curve(up)
    c.curve(down)
    for v in (8, 30):
        c.tick(s(v, 0), (0, 1))
        c.label(s(v, 0), str(v), pos="below", size="scriptsize")
        c.tick(s(0, v), (1, 0))
        c.label(s(0, v), str(v), pos="left", size="scriptsize")
    (a0, b0), (a1, _), (a2, b2), (a3, _) = CHAIN
    c.arrow(s(a0 - 0.8, b0), s(a1 + 0.8, b0), color="ink", width=1.0)
    c.arrow(s(a1 + 0.5, b0 - 0.5), s(a2 - 0.5, b2 + 0.5), color="ink", width=0.8, dash="dashed")
    c.arrow(s(a2 - 0.8, b2), s(a3 + 0.8, b2), color="ink", width=1.0)
    for (a, b), pos in zip(CHAIN, ("right", "above left", None, "left")):
        c.point(s(a, b), f"({a}, {b})" if pos else None, pos=pos or "auto", size="scriptsize", r=2.0, halo=True)
    c.label(s(a2, b2 - 0.5), f"({a2}, {b2})", pos="right", size="scriptsize", gap=3.6)
