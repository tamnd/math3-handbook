"""F7, Chapter 10, fig:univ-constraints. Five level constraints l ≤ m and their verdicts.

The program decides each constraint by trying every valuation with values 0 to 4, finds the first valuation that
fails, and checks the verdicts against those of alg:univ-levels printed by examples/F7/univ: three hold, and
max u v ≤ imax u v fails at u = 1, v = 0 and 2 ≤ max 1 (u+1) fails at u = 0.
"""

from itertools import product

from f7univ import value

from mhb.figlib import FULL, figure

U1 = ("succ", "u")
NODES = {"u": ("u", (0.55, 0.3)), "u+1": (U1, (0.55, 1.45)),
         "imax": (("imax", "u", "v"), (2.05, 0.3)), "max": (("max", "u", "v"), (2.05, 1.45)),
         "1": (1, (3.45, 0.3)), "2": (2, (4.65, 0.3)), "m1": (("max", 1, ("succ", "u")), (4.05, 1.45))}
TEX = {"u": "u", "u+1": "u + 1", "imax": r"\mathrm{imax}\,u\,v", "max": r"\mathrm{max}\,u\,v", "1": "1", "2": "2",
       "m1": r"\mathrm{max}\,1\,(u + 1)"}
EDGES = [("u", "u+1"), ("imax", "max"), ("max", "imax"), ("1", "m1"), ("2", "m1")]


def fails(l, m):
    for u, v in product(range(5), repeat=2):
        rho = {"u": u, "v": v}
        if value(l, rho) > value(m, rho):
            return rho
    return None


VERDICT = {e: fails(NODES[e[0]][0], NODES[e[1]][0]) for e in EDGES}
assert [VERDICT[e] is None for e in EDGES] == [True, True, False, True, False]
assert VERDICT[("max", "imax")] == {"u": 1, "v": 0} and VERDICT[("2", "m1")]["u"] == 0
WHY = {("max", "imax"): "u = 1, v = 0", ("2", "m1"): "u = 0"}

H = 2.0
ALT = ("A legend at the top: blue, holds for all values; orange, fails, with a case. Seven level expressions joined by arrows; an arrow from l to m asks l at most m. Blue arrows hold: u to u + 1, "
       "imax u v to max u v, and 1 to max 1 (u + 1). Orange arrows fail: max u v to imax u v, marked u = 1, v = 0, and 2 to "
       "max 1 (u + 1), marked u = 0.")


@figure("f7-univ-constraints", size=(FULL, H), alt=ALT)
def constraints(c):
    c.view(0, FULL, 0, H)
    for k, (_, p) in NODES.items():
        c.label(p, TEX[k], pos="center", size="footnotesize")
    for e in EDGES:
        (p, q), ok = (NODES[e[0]][1], NODES[e[1]][1]), VERDICT[e] is None
        off = 0.0
        if e in (("imax", "max"), ("max", "imax")):
            off = -0.15 if e[0] == "imax" else 0.15
        a, b = (p[0] + off, p[1] + (0.15 if p[1] < q[1] else -0.15)), (q[0] + off, q[1] + (-0.15 if p[1] < q[1]
                                                                                          else 0.15))
        c.arrow(a, b, color="series1" if ok else "series2", width=0.6)
        if not ok:
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            c.label((mid[0] + 0.05, mid[1]), WHY[e], pos="right", size="scriptsize", color="series2")
    for x, col, words in ((0.3, "series1", "holds for all values"), (2.3, "series2", "fails, with a case")):
        c.arrow((x, H - 0.12), (x + 0.3, H - 0.12), color=col, width=0.6)
        c.text((x + 0.38, H - 0.12), words, pos="right", size="scriptsize", color="muted")
