"""G27, Chapter 3, fig:stch-omega-one. An eventually constant continuous map on [0, omega_1) and its value at omega_1.

The ordinal omega k + n (k = 0, 1, 2, 3, n = 0, ..., 14) is drawn at x = 2 k + 2 (1 - 0.7^n), so that each block crowds
towards the next limit omega (k + 1) at x = 2 (k + 1). The map is f(n) = 1 - 1/(n + 1) on the first block and 1 from
omega on; the added point omega_1 is drawn at the right with the value 1. The program checks that the positions
increase and stay below the next limit, that f increases on the first block towards 1, and that f is 1 on the
later blocks.
"""

from mhb.figlib import FULL, figure

H = 1.2   # the height of the value 1
NS = range(15)


def xpos(k, n):
    return 2 * k + 2 * (1 - 0.7 ** n)


def f(k, n):
    return 1 - 1 / (n + 1) if k == 0 else 1.0


XS = [xpos(k, n) for k in range(4) for n in NS]
assert all(a < b for a, b in zip(XS, XS[1:]))
assert all(xpos(k, n) < 2 * (k + 1) for k in range(4) for n in NS)
assert all(f(0, n) < f(0, n + 1) < 1 for n in range(14))
assert all(f(k, n) == 1.0 for k in range(1, 4) for n in NS)

ALT = ("A horizontal axis with marks 0, omega, omega times 2 and omega times 3, then a gap and a point omega 1 at the right. "
       "Above the axis, dots show the values of a map: on the first block the dots rise towards the dashed level 1 "
       "as they crowd towards omega; from omega on all dots lie on the level 1, and the added point omega 1 has a dot "
       "at the level 1 too.")


@figure("g27-stch-omega-one", size=(FULL * 0.9, 1.5), panels=1, alt=ALT)
def plot(c):
    c.segment((0.0, 0.0), (8.0, 0.0), color="ink", width=0.8)
    c.segment((8.0, 0.0), (8.8, 0.0), color="ink", width=0.8, dash="dotted")
    c.helper((0.0, H), (9.4, H))
    c.label((0.0, H), "1", pos="left", size="footnotesize")
    for k, name in enumerate(["0", r"\omega", r"\omega \cdot 2", r"\omega \cdot 3"]):
        c.segment((2 * k, -0.07), (2 * k, 0.07), color="ink", width=0.8)
        c.label((2 * k, -0.07), name, pos="below", size="footnotesize")
    for k in range(4):
        for n in NS:
            c.point((xpos(k, n), H * f(k, n)), r=1.2, color="accent")
    c.point((9.4, 0.0), r=1.8, color="accent")
    c.label((9.4, -0.07), r"\omega_1", pos="below", size="footnotesize")
    c.point((9.4, H), r=1.8, color="accent")
    c.view(-0.5, 9.8, -0.55, 1.45)
