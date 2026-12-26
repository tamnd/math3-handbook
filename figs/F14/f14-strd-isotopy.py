"""F14, Chapter 3, fig:strd-isotopy. A progressive plane graph before and after a deformation, and a strand that turns.

The program checks that the height falls along each strand of the first two graphs, and that it does not on the third.
"""

from mhb.figlib import FULL, figure

from _strings14 import box, down, frame, strand, turn

TOP = 3.4
# The nodes f and g, then the strands as lists of points.
BEFORE = ((0.7, 2.3), (2.3, 1.1), [[(0.6, TOP), "f"], ["f", (0.2, 0.0)], ["f", (1.2, 0.0)], [(1.7, TOP), "g"],
                                   [(2.8, TOP), "g"], ["g", (2.4, 0.0)]])
AFTER = ((0.8, 1.0), (2.2, 2.4), [[(0.6, TOP), (0.3, 2.1), "f"], ["f", (0.2, 0.0)], ["f", (1.2, 0.0)],
                                  [(1.7, TOP), "g"], [(2.8, TOP), "g"], ["g", (2.6, 1.0), (2.4, 0.0)]])
BENT = [(0.6, TOP), (0.6, 1.3)] + turn(0.6, 1.5, 1.3, -0.6) + turn(1.5, 2.4, 2.1, 0.6) + [(2.4, 0.0)]


def curves(f, g, strands):
    at = {"f": f, "g": g}
    return [down([at[p] if isinstance(p, str) else p for p in s]) for s in strands]


falls = lambda pts: all(q[1] < p[1] for p, q in zip(pts, pts[1:]))
assert all(falls(s) for graph in (BEFORE, AFTER) for s in curves(*graph))
assert not falls(BENT)
assert BEFORE[0][1] > BEFORE[1][1] and AFTER[0][1] < AFTER[1][1]

ALT = ("Three pictures. In the first one the box f, with one strand above and two below, stands higher than the box g on "
       "its right, which has two strands above and one below. In the second one the same strands are curved, and g "
       "stands higher than f. In both pictures all strands go down. In the third picture one strand goes down, turns "
       "up, and goes down again.")


@figure("f14-strd-isotopy", size=(FULL, 2.4), alt=ALT)
def isotopy(a):
    step = 4.2
    move = lambda pts, k: [(p[0] + k * step, p[1]) for p in pts]
    for k, graph in enumerate((BEFORE, AFTER)):
        for s in curves(*graph):
            strand(a, move(s, k))
        for name, p in zip("fg", graph):
            box(a, move([p], k)[0], name)
    strand(a, move(BENT, 2), color="accent")
    for k, words in enumerate(("before", "after", "not progressive")):
        frame(a, k * step - 0.1, 0.0, k * step + 3.1, TOP)
        a.text((k * step + 1.5, -0.4), words, size="footnotesize")
    a.arrow((3.3, TOP / 2), (3.9, TOP / 2))
