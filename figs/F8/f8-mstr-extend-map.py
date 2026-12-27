"""F8, Chapter 1, fig:mstr-extend-map. A partial elementary map f on A and its extension g on all of M.

The program checks the positions: f sends the point of A into N, g agrees with f there, and g sends the second point
to a point of N* outside N. The boxes lie inside each other as the sets do.
"""

from mhb.figlib import FULL, figure, tint

M, A = (0, 0, 2.9, 2.7), (0.3, 0.3, 2.6, 1.3)
NSTAR, N = (4.6, 0, 9.0, 2.7), (4.9, 0.3, 7.5, 1.9)
a, m = (1.7, 0.75), (1.7, 2.05)
fa, gm = (6.1, 0.95), (8.25, 2.05)


def inside(p, box):
    return box[0] < p[0] < box[2] and box[1] < p[1] < box[3]


assert inside(a, A) and inside(m, M) and not inside(m, A)
assert inside(fa, N) and inside(gm, NSTAR) and not inside(gm, N)
assert all(inside((s[0], s[1]), b) and inside((s[2], s[3]), b) for s, b in ((A, M), (N, NSTAR)))

ALT = ("Two large frames. The left frame M contains a smaller frame A. The right frame N* contains a smaller frame "
       "N. An arrow labelled f goes from the point a in A to the point f(a) in N. A dashed arrow labelled g goes from "
       "the point m in M outside A to the point g(m) in N* outside N.")


@figure("f8-mstr-extend-map", size=(FULL * 0.95, 1.9), alt=ALT)
def extend(c):
    def box(b, name, light, corner="above right"):
        c.rounded_rect(*b, 0.15, color="ink", width=0.8, fill=tint("accent", light))
        c.label((b[0], b[3]), name, pos="below right", size="footnotesize", gap=4)

    box(M, "M", 0.96)
    box(A, "A", 0.82)
    box(NSTAR, "N^*", 0.96)
    box(N, "N", 0.82)

    def go(p, q, **kw):
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        t = 0.13 / d
        c.arrow((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])),
                (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1])), **kw)

    go(a, fa, color="ink", width=0.8)
    go(m, gm, color="accent", width=0.8, dash="dashed")
    c.point(a, r=2.2)
    c.label(a, "a", pos="left", size="footnotesize", gap=4)
    c.point(m, r=2.2, color="accent")
    c.label(m, "m", pos="left", size="footnotesize", gap=4, color="accent")
    c.point(fa, r=2.2)
    c.label(fa, "f(a) = g(a)", pos="below", size="footnotesize", gap=4)
    c.point(gm, r=2.2, color="accent")
    c.label(gm, "g(m)", pos="below", size="footnotesize", gap=4, color="accent")
    c.label((3.75, 0.85), "f", pos="below", size="footnotesize", gap=3)
    c.label((3.75, 2.05), "g", pos="above", size="footnotesize", gap=3, color="accent")
