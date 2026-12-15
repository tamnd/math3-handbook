"""A3, Chapter 4, fig:act-square-colourings. The 2-colourings of a 2 by 2 grid under rotation.

The group of the four rotations of the grid acts on the 2^4 = 16 colourings of its cells. The program finds the
orbits by brute force: six orbits, of sizes 1, 4, 4, 2, 4, 1, and checks Burnside's count
(16 + 2 + 4 + 2) / 4 = 6.
"""

from mhb.figlib import FULL, figure, tint

CELLS = [(0, 1), (1, 1), (1, 0), (0, 0)]   # cells in turning order: top left, top right, bottom right, bottom left


def turn(c):
    return (c[3], c[0], c[1], c[2])


ALL = [tuple((m >> i) & 1 for i in range(4)) for m in range(16)]
ORBITS, seen = [], set()
for c in sorted(ALL, key=lambda c: (sum(c), c)):
    if c in seen:
        continue
    o = [c]
    while turn(o[-1]) != c:
        o.append(turn(o[-1]))
    seen.update(o)
    ORBITS.append(o)
assert len(ORBITS) == 6 and sorted(len(o) for o in ORBITS) == [1, 1, 2, 4, 4, 4]
FIX = [sum(1 for c in ALL if c == g(c)) for g in (lambda c: c, turn, lambda c: turn(turn(c)),
                                                   lambda c: turn(turn(turn(c))))]
assert FIX == [16, 2, 4, 2] and sum(FIX) // 4 == 6

ALT = ("Sixteen small two by two grids with cells shaded or white, arranged in six groups. The groups have 1, 4, 4, "
       "2, 4 and 1 grids, and the grids in one group are turns of each other: all white; one shaded cell; two "
       "shaded cells side by side; two shaded cells on a diagonal; three shaded cells; all shaded.")


@figure("a3-act-square-colourings", size=(FULL, 1.5), alt=ALT)
def colourings(c):
    x = 0.0
    s = 0.32
    for o in ORBITS:
        w = len(o) * (2 * s + 0.15) - 0.15
        c.rounded_rect(x - 0.12, -0.12, x + w + 0.12, 2 * s + 0.12, 0.08, color="muted", width=0.5)
        for k, col in enumerate(o):
            x0 = x + k * (2 * s + 0.15)
            for i, (a, b) in enumerate(CELLS):
                p = (x0 + a * s, b * s)
                c.polygon([p, (p[0] + s, p[1]), (p[0] + s, p[1] + s), (p[0], p[1] + s)], color="ink", width=0.6,
                          fill=tint("accent", 0.3) if col[i] else "white")
        c.text((x + w / 2, -0.2), str(len(o)), pos="below", size="scriptsize")
        x += w + 0.4
