"""F7, Chapter 10, fig:univ-loop. The size of Hurkens's term under normal-order reduction with * : *.

SIZES is the trace of alg:univ-hurkens, printed by `univ -hurkens 20000 -every 1000` in examples/F7/univ:
the number of nodes of the term at steps 0, 1000, ..., 20000. The program checks the first and last values given
in the text, that the run is not monotone (two drops), and plots the points with axes drawn by hand.
"""

from mhb.figlib import FULL, figure

SIZES = [2553, 19175, 26083, 31383, 36695, 40151, 43847, 47311, 50503, 52583, 58331, 57883, 61883, 66203, 67035,
         68507, 71415, 73371, 76763, 75715, 79239]
STEP, LIMIT, YMAX = 1000, 20000, 80000
assert len(SIZES) == LIMIT // STEP + 1 and SIZES[0] == 2553 and SIZES[-1] == 79239
DROPS = [i for i in range(1, len(SIZES)) if SIZES[i] < SIZES[i - 1]]
assert [i * STEP for i in DROPS] == [11000, 19000]

H = 2.3
X0, X1, Y0, Y1 = 0.75, 5.1, 0.35, 2.15
ALT = ("A plot of the size of the term, from 0 to 80000 nodes, against the beta-steps, from 0 to 20000. The points "
       "rise from 2553 at step 0 to 79239 at step 20000, fast at first and then slower, with small drops at steps "
       "11000 and 19000. A box at the lower right, under the points, reads: lambda star, types; lambda U minus, "
       "types; lambda C, fails.")


def at(i, s):
    return (X0 + (X1 - X0) * i * STEP / LIMIT, Y0 + (Y1 - Y0) * s / YMAX)


@figure("f7-univ-loop", size=(FULL, H), alt=ALT)
def loop(c):
    c.view(0, FULL, 0, H)
    c.arrow((X0, Y0), (X1 + 0.12, Y0), color="muted", width=0.5)
    c.arrow((X0, Y0), (X0, Y1 + 0.1), color="muted", width=0.5)
    for k in range(0, LIMIT + 1, 5000):
        p = at(k // STEP, 0)
        c.segment(p, (p[0], p[1] - 0.04), color="muted", width=0.4)
        c.label(p, str(k), pos="below", size="scriptsize", color="muted", gap=3)
    for s in range(0, YMAX + 1, 20000):
        p = at(0, s)
        c.segment(p, (p[0] - 0.04, p[1]), color="muted", width=0.4)
        c.label(p, str(s), pos="left", size="scriptsize", color="muted", gap=3)
    c.text((X1 + 0.12, Y0 + 0.1), "steps", pos="left", size="scriptsize", color="muted")
    c.text((X0 + 0.06, Y1 + 0.1), "nodes", pos="right", size="scriptsize", color="muted")
    pts = [at(i, s) for i, s in enumerate(SIZES)]
    c.polyline(pts, color="series1", width=0.6)
    for i, p in enumerate(pts):
        c.point(p, color="series2" if i in DROPS else "series1", r=1.3)
    bx, by = 3.35, 1.15
    c.rounded_rect(bx, by - 0.62, bx + 1.7, by, 0.06, color="muted", width=0.4)
    for j, (sys, words, col) in enumerate(((r"\lambda{*}", "types", "series1"),
                                           (r"\lambda U^{-}", "types", "series1"),
                                           (r"\lambda C", "fails", "series2"))):
        y = by - 0.12 - 0.19 * j
        c.label((bx + 0.1, y), sys, pos="right", size="scriptsize", gap=0)
        c.text((bx + 0.65, y), words, pos="right", size="scriptsize", color=col)
