"""F8 Chapter 4, fig:qelm-test. Two models M and N with a common substructure A, a solution d in M and a solution e.

The program checks the places: A lies in both models, d lies in M and not in N, and e lies in the elementary extension
of N and not in M.
"""

from mhb.figlib import FULL, figure, tint

M, N, STAR = (0.0, 0.0, 5.0, 2.6), (3.2, 0.0, 7.6, 2.6), (3.0, -0.35, 9.4, 2.95)
A = (3.5, 0.55, 4.7, 2.05)
D, E, PAR = (1.4, 1.3), (6.4, 1.3), (4.1, 1.3)


def inside(p, r):
    return r[0] < p[0] < r[2] and r[1] < p[1] < r[3]


assert all(inside((A[i], A[j]), r) for i in (0, 2) for j in (1, 3) for r in (M, N, STAR))
assert all(inside((N[i], N[j]), STAR) for i in (0, 2) for j in (1, 3))
assert inside(D, M) and not inside(D, STAR) and inside(E, N) and not inside(E, M) and inside(PAR, A)

ALT = ("Two overlapping rounded frames M and N. In the overlap is a smaller shaded frame A with the point a. The "
       "point d is in M outside N, and the point e with a question mark is in N outside M. A dashed frame N* "
       "surrounds N. Arrows go from d and from e to a.")


@figure("f8-qelm-test", size=(FULL * 0.95, 2.0), alt=ALT)
def test(c):
    c.rounded_rect(*M, 0.35, color="ink", width=0.9)
    c.rounded_rect(*N, 0.35, color="ink", width=0.9)
    c.rounded_rect(*STAR, 0.45, color="muted", width=0.8, dash="dashed")
    c.rounded_rect(*A, 0.2, color="accent", width=0.9, fill=tint("accent", 0.85))
    c.label((0.45, 2.15), r"\mathfrak{M}", pos="center")
    c.label((7.15, 2.15), r"\mathfrak{N}", pos="center")
    c.label((8.95, 2.45), r"\mathfrak{N}^*", pos="center", color="muted")
    c.label((3.85, 1.77), r"\mathfrak{A}", pos="center", color="accent", size="small")
    for p, s in ((D, 1), (E, -1)):
        c.arrow((p[0] + s * 0.15, p[1]), (PAR[0] - s * 0.15, PAR[1]), color="muted", width=0.7)
    c.point(D, r=2.3)
    c.point(E, r=2.3, hollow=True)
    c.point(PAR, r=2.3, color="accent")
    c.label(D, "d", pos="left", gap=5)
    c.label(E, "e\\,?", pos="right", gap=5)
    c.label(PAR, "a", pos="below", gap=5, color="accent")
    c.label((2.2, 1.3), r"\varphi(d, a)", pos="above", size="small", gap=4)
    c.label((5.65, 1.3), r"\varphi(e, a)", pos="above", size="small", gap=4)
