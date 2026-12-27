"""F8, Chapter 2, fig:cpct-amalgam. The square of elementary embeddings for a common elementary substructure.

The program checks on a small example of maps that the square commutes: the two ways from A to K agree, and the
images of M and N in K can overlap more than on A or not.
"""

from mhb.figlib import FULL, figure

A, M, N = {0, 1}, {0, 1, "s"}, {0, 1, "t"}
for image in ("t", "new"):
    g = {0: 0, 1: 1, "s": image}
    K = N | set(g.values())
    assert all(g[a] == a for a in A) and len(set(g.values())) == len(M) and N <= K
    assert ({g[m] for m in M} & N == A) == (image == "new")

ALT = ("A square. The structure A is at the left, M at the top, N at the bottom and K at the right. Arrows with the "
       "sign for elementary substructure go from A to M and from A to N. A dashed arrow g goes from M to K, and a "
       "dashed arrow with the same sign goes from N to K.")


@figure("f8-cpct-amalgam", size=(FULL * 0.6, 1.9), alt=ALT)
def amalgam(c):
    at = {"A": (0, 0), "M": (2.6, 1.4), "N": (2.6, -1.4), "K": (5.2, 0)}

    def go(p, q, text, pos, color="ink", dash="solid", r=0.42):
        p, q = at[p], at[q]
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.arrow((p[0] + r * u[0], p[1] + r * u[1]), (q[0] - r * u[0], q[1] - r * u[1]), color=color, width=0.8,
                dash=dash)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), text, pos=pos, size="small", gap=3, color=color)

    for k, p in at.items():
        c.label(p, rf"\mathfrak{{{k}}}", pos="center")
    go("A", "M", r"\preccurlyeq", "above left")
    go("A", "N", r"\preccurlyeq", "below left")
    go("M", "K", "g", "above right", color="accent", dash="dashed")
    go("N", "K", r"\preccurlyeq", "below right", color="accent", dash="dashed")
