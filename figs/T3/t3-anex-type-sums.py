"""T3, Chapter 9, fig:anex-type-sums. The points of a type I sum and of a type II sum under the hyperbola mn <= 60.

The program checks that the two rows and strips contain only points under the curve."""

from mhb.figlib import FULL, figure

N, D, U, V = 60, 4, 4, 4
ROWS = {d: N // d for d in range(1, D + 1)}
STRIP = [(m, n) for m in range(U + 1, N // (V + 1) + 1) for n in range(V + 1, N // m + 1)]
assert ROWS == {1: 60, 2: 30, 3: 20, 4: 15} and max(m for m, _ in STRIP) == 12 and all(m * n <= N for m, n in STRIP)
ALT = ("Two panels with the curve mn = 60 and points under it. Left: four long horizontal rows of points at the heights "
       "d = 1, 2, 3, 4, with 60, 30, 20 and 15 points. Right: the points with m greater than 4 and n greater than 4. A "
       "light strip covers the points with m from 5 to 8, and a darker one those with m from 9 to 12.")


@figure("t3-anex-type-sums", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def types(a, b):
    curve = lambda x0, x1: [(x, N / x) for x in (x0 + (x1 - x0) * i / 100 for i in range(101))]
    a.axes(0, 62, 0, 12, xlabel="m", ylabel="d", xticks=[20, 40, 60], yticks=[1, 2, 3, 4], over=0.8, zero="")
    a.curve(curve(5, 62), width=1.0)
    for d, r in ROWS.items():
        a.segment((1, d), (r, d), color="light", width=0.5)
        for m in range(1, r + 1):
            a.point((m, d), r=0.8)
    a.label((24, 6.5), "md = 60", pos="center", size="footnotesize")
    for m0, m1, k in ((U, 2 * U, 0.88), (2 * U, N / V, 0.72)):
        b.region([(m0 + 0.5, V + 0.5)] + [p for p in curve(m0 + 0.5, min(m1 + 0.5, N / (V + 0.5)))] +
                 [(min(m1 + 0.5, N / (V + 0.5)), V + 0.5)], k=k)
    b.axes(0, 16, 0, 16, xlabel="m", ylabel="n", xticks=[U, 2 * U, 4 * U], yticks=[V], over=0.9, zero="",
           xticklabels=["U", "2U", "4U"], yticklabels=["V"])
    b.curve(curve(3.75, 16), width=1.0)
    for x in (U + 0.5,):
        b.segment((x, V + 0.5), (x, N / x), width=0.6)
    b.segment((U + 0.5, V + 0.5), (N / (V + 0.5), V + 0.5), width=0.6)
    for p in STRIP:
        b.point(p, r=1.0)
    b.label((9.6, 8.6), "mn = 60", pos="center", size="footnotesize")
