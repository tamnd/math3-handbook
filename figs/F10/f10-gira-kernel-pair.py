"""F10, Chapter 4, fig:gira-kernel-pair. The kernel pair of a surjection of finite sets.

The surjection f sends the six points 1 to 6 onto a, b, c with the fibers {1, 2, 3}, {4, 5} and {6}. The program
computes the kernel pair K = {(x, x') : f(x) = f(x')}, checks that it has 9 + 4 + 1 = 14 elements, that it is
reflexive, symmetric and transitive, and that its classes are the fibers.
"""

from mhb.figlib import FULL, figure

X = [1, 2, 3, 4, 5, 6]
F = {1: "a", 2: "a", 3: "a", 4: "b", 5: "b", 6: "c"}
B = ["a", "b", "c"]
K = {(x, y) for x in X for y in X if F[x] == F[y]}
assert len(K) == 14 == 9 + 4 + 1
assert all((x, x) in K for x in X)
assert all((y, x) in K for x, y in K)
assert all((x, z) in K for x, y in K for y2, z in K if y == y2)
CLASSES = {frozenset(y for y in X if (x, y) in K) for x in X}
FIBERS = {frozenset(x for x in X if F[x] == b) for b in B}
assert CLASSES == FIBERS and sorted(len(s) for s in FIBERS) == [1, 2, 3]

ALT = ("Two panels. In the first, six points in a top row map by arrows onto three points in a bottom row: the first "
       "three go to a, the next two to b, and the last one to c. In the second, a six by six grid of small grey "
       "dots stands for the pairs of points. Three square blocks along the diagonal, of sides three, two and one, "
       "are shaded, and their fourteen dots are filled.")

XAT = {x: (0.6 * (x - 1), 1.6) for x in X}
BAT = {"a": (0.6, 0.0), "b": (2.1, 0.0), "c": (3.0, 0.0)}


@figure("f10-gira-kernel-pair", size=(FULL * 0.85, 2.0), panels=2, share=False, alt=ALT)
def kernel_pair(a, b):
    for x in X:
        a.point(XAT[x], label=str(x), pos="above", size="footnotesize")
        p, q = XAT[x], BAT[F[x]]
        a.arrow((p[0] + 0.08 * (q[0] - p[0]), p[1] - 0.12), (q[0] - 0.08 * (q[0] - p[0]), q[1] + 0.14),
                color="muted", width=0.6)
    for y in B:
        a.point(BAT[y], label=y, pos="below", size="footnotesize")
    a.label((3.05, 0.8), "f", pos="right")
    a.caption = "$f$, onto three points"
    s = 0.4
    for blk in sorted(FIBERS, key=min):
        lo, hi = min(blk), max(blk)
        b.region([(s * (lo - 1) - 0.17, -s * (hi - 1) - 0.17), (s * (hi - 1) + 0.17, -s * (hi - 1) - 0.17),
                  (s * (hi - 1) + 0.17, -s * (lo - 1) + 0.17), (s * (lo - 1) - 0.17, -s * (lo - 1) + 0.17)],
                 color="accent")
    for x in X:
        for y in X:
            if (x, y) in K:
                b.point((s * (x - 1), -s * (y - 1)), color="accent", r=1.9)
            else:
                b.point((s * (x - 1), -s * (y - 1)), color="light", r=1.3)
    for x in X:
        b.label((s * (x - 1), 0.25), str(x), pos="above", size="scriptsize")
        b.label((-0.25, -s * (x - 1)), str(x), pos="left", size="scriptsize")
    b.caption = f"the kernel pair, {len(K)} pairs"
