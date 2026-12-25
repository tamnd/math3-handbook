"""N16, Chapter 10, fig:edc-components. The cycles of the cat map (x, y) -> (2x + y, x + y) on the grid modulo 5.

The program finds the cycles and asserts the lengths 1, 2, 2, 10, 10.
"""

from mhb.figlib import FULL, figure

seen, CYCLES = set(), []
for x in range(5):
    for y in range(5):
        p, c = (x, y), []
        while p not in seen:
            seen.add(p)
            c.append(p)
            p = ((2 * p[0] + p[1]) % 5, (p[0] + p[1]) % 5)
        if c:
            CYCLES.append(c)
CYCLES.sort(key=len)
assert [len(c) for c in CYCLES] == [1, 2, 2, 10, 10] and len(seen) == 25

ALT = ("A grid of 5 by 5 points with the coordinates 0 to 4. The point (0, 0) has a cross. Two points have filled "
       "squares and two have empty squares. Ten points are filled circles, and ten are empty circles.")


@figure("n16-edc-components", size=(FULL * 0.55, 2.5), alt=ALT)
def components(s):
    for k in range(5):
        s.segment((k, 0), (k, 4), color="muted", width=0.25)
        s.segment((0, k), (4, k), color="muted", width=0.25)
        s.label((k, -0.15), str(k), pos="below", size="footnotesize", gap=4)
        s.label((-0.15, k), str(k), pos="left", size="footnotesize", gap=4)
    one, two, other, ten, last = CYCLES
    for x, y in one:
        s.segment((x - 0.15, y - 0.15), (x + 0.15, y + 0.15), color="ink", width=1.3)
        s.segment((x - 0.15, y + 0.15), (x + 0.15, y - 0.15), color="ink", width=1.3)
    for cyc, fill in ((two, "ink"), (other, "white")):
        for x, y in cyc:
            s.polygon([(x - 0.15, y - 0.15), (x + 0.15, y - 0.15), (x + 0.15, y + 0.15), (x - 0.15, y + 0.15)],
                      fill=fill, color="ink", width=1.0)
    for p in ten:
        s.point(p, color="accent", r=4.2)
    for p in last:
        s.point(p, color="accent", r=4.2, hollow=True)
