"""A15, Chapter 6, fig:frbg-partition. The 21 maps x -> ax + b of F_7 with a in {1, 2, 4}: the kernel and the stabilizers."""

from mhb.figlib import FULL, figure, tint

MAPS = [(a, b) for a in (1, 2, 4) for b in range(7)]


def fixed(m):
    return [x for x in range(7) if (m[0] * x + m[1]) % 7 == x]


KERNEL = [m for m in MAPS if not fixed(m)] + [(1, 0)]
FIX = {x: [m for m in MAPS if fixed(m) == [x]] for x in range(7)}
assert sorted(KERNEL) == [(1, b) for b in range(7)] and all(sorted(m[0] for m in FIX[x]) == [2, 4] for x in range(7))
ALT = ("A row of seven cells with x, x + 1 up to x + 6 in one shaded frame. Below it are seven frames side by side, each with two cells. "
       "The first one has 2x and 4x, the second one 2x + 6 and 4x + 4, and so on. Below the frames are the numbers 0 to 6.")


def name(m):
    a, b = m
    return ("" if a == 1 else str(a)) + "x" + (f"+{b}" if b else "")


@figure("a15-frbg-partition", size=(FULL * 0.9, 1.9), alt=ALT)
def partition(c):
    dx, dy = 1.35, 0.62
    c.rounded_rect(-0.62, -0.3, 6 * dx + 0.62, 0.3, 0.12, color="accent", width=1.1, fill=tint("accent", 0.8))
    c.label((-0.75, 0), "N", pos="left", size="small")
    for b in range(7):
        c.label((b * dx, 0), name((1, b)), pos="center", size="small")
    for x in range(7):
        c.rounded_rect(x * dx - 0.56, -2.02, x * dx + 0.56, -0.72, 0.12, color="ink", width=0.9)
        for k, m in enumerate(sorted(FIX[x])):
            c.label((x * dx, -1.06 - k * dy + 0.02), name(m), pos="center", size="small")
        c.label((x * dx, -2.35), str(x), pos="center", size="small", color="muted")
    c.label((-0.75, -2.35), "x", pos="left", size="small", color="muted")
