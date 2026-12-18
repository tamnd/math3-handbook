"""A5, Chapter 6, fig:ftgt-fta. The tower in the Galois proof of the fundamental theorem of algebra.

L is a Galois extension of R containing C, with G = Gal(L/R) of order 2^k m, m odd. A Sylow 2-subgroup P has fixed
field L^P of odd degree m over R, so m = 1 by the intermediate value theorem. Then Gal(L/C) is a 2-group; if it is
not trivial it has a subgroup of index 2, whose fixed field E would have degree 2 over C, which is impossible. The
program checks the degree bookkeeping for a sample order |G| = 2^3 * 3: [L^P : R] = 3 and [L : L^P] = 8.
"""

from mhb.figlib import figure

k, m = 3, 3
order = 2 ** k * m
assert order // 2 ** k == m and m % 2 == 1

ALT = ("A tower of fields drawn upward from R. On the left, R, then C of degree 2 over R, then E of degree 2 over C "
       "with a cross on the edge from C, then L at the top. On the right, R, then L to the P, the fixed field of a Sylow "
       "2-subgroup, of odd degree m over R, then L at the top, of degree 2 to the k over L to the P. Notes: odd "
       "degree forces m = 1; no field of degree 2 over C, so L = C.")


@figure("a5-ftgt-fta", size=(4.6, 2.6), alt=ALT)
def tower(c):
    R, Lt = (0, 0), (0, 3)
    C, E = (-1.0, 1.0), (-1.0, 2.0)
    LP = (1.0, 1.5)
    nodes = {R: r"\mathbb{R}", Lt: "L", C: r"\mathbb{C}", E: "E", LP: r"L^P"}
    for p, q, lab, col in ((R, C, "2", "ink"), (C, E, "2", "accent"), (E, Lt, "", "muted"),
                           (R, LP, "m \\text{ odd}", "ink"), (LP, Lt, "2^k", "ink")):
        (a, b), (x, y) = p, q
        dx, dy = x - a, y - b
        n = (dx * dx + dy * dy) ** 0.5
        s = 0.22 / n
        c.segment((a + s * dx, b + s * dy), (x - s * dx, y - s * dy), color=col, width=0.6,
                  dash="dashed" if col != "ink" else "solid")
        if lab:
            side = "left" if x <= a else "right"
            t = 0.25 if col == "accent" else 0.5
            c.label((a + t * dx, b + t * dy), lab, pos=side, size="footnotesize", color=col)
    for p, t in nodes.items():
        c.label(p, t, pos="center", size="footnotesize", color="accent" if p == E else "ink")
    ex, ey = E[0], (C[1] + E[1]) / 2
    c.segment((ex - 0.12, ey - 0.12), (ex + 0.12, ey + 0.12), color="accent", width=0.8)
    c.segment((ex - 0.12, ey + 0.12), (ex + 0.12, ey - 0.12), color="accent", width=0.8)
    c.text((-1.3, 2.0), "no quadratic extension of $\\mathbb{C}$", pos="left", size="scriptsize", color="accent")
    c.text((1.3, 1.5), "intermediate value theorem: $m = 1$", pos="right", size="scriptsize")
