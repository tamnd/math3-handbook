"""F10, Chapter 5, fig:etop-colimit-dual. A coequalizer seen from the power objects.

Y = {0, 1, 2, 3, 4}, X = {0, 1}, f = (0, 1) and g = (1, 2). The program lists the subsets S of Y with
f^{-1}(S) = g^{-1}(S), checks that there are 8 of them and that they are exactly the unions of the classes
{0, 1, 2}, {3} and {4} of the coequalizer.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

Y, XX = [0, 1, 2, 3, 4], [0, 1]
F, G = {0: 0, 1: 1}, {0: 1, 1: 2}
CLASSES = [frozenset({0, 1, 2}), frozenset({3}), frozenset({4})]


def inv(h, S):
    return {x for x in XX if h[x] in S}


GOOD = [frozenset(s) for k in range(6) for s in combinations(Y, k) if inv(F, set(s)) == inv(G, set(s))]
UNIONS = {frozenset().union(*cs) for k in range(4) for cs in combinations(CLASSES, k)}
assert len(GOOD) == 8 and set(GOOD) == UNIONS


def name(S):
    return "\\varnothing" if not S else "\\{" + ",".join(str(y) for y in sorted(S)) + "\\}"


ALT = ("Two panels. In the first, two dots for X on the left with arrows f and g into a column of five dots for Y; "
       "f sends the dots to 0 and 1 and g to 1 and 2. Rounded boxes group 0, 1, 2 into one class and 3 and 4 into "
       "classes of their own. In the second, the eight sets S with equal inverse images, arranged as a cube by "
       "inclusion, from the empty set at the bottom to the whole set at the top.")


@figure("f10-etop-colimit-dual", size=(FULL * 0.9, 2.4), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def dual(a, b):
    a.view(-0.8, 3.0, -0.6, 5.0)
    ypos = {y: (2.0, 4.0 - y) for y in Y}
    xpos = {0: (0.0, 3.3), 1: (0.0, 1.7)}
    for cl in CLASSES:
        lo, hi = 4.0 - max(cl), 4.0 - min(cl)
        a.rounded_rect(1.75, lo - 0.3, 2.25, hi + 0.3, 0.2, color="accent", width=0.6)
    for y in Y:
        a.point(ypos[y], label=str(y), pos="right", gap=8)
    for x in XX:
        a.point(xpos[x])
        for h, col, dash in ((F, "ink", "solid"), (G, "muted", "dashed")):
            q = ypos[h[x]]
            a.arrow((0.1, xpos[x][1]), (1.85, q[1]), color=col, width=0.6, dash=dash)
    a.label((0.0, 4.0), "X", pos="center")
    a.label((2.0, 4.75), "Y", pos="center")
    a.label((0.8, 3.75), "f", pos="center", size="footnotesize")
    a.label((0.9, 1.5), "g", pos="center", size="footnotesize", color="muted")
    a.caption = "$f, g \\colon X \\to Y$ and the classes of $Q$"
    b.view(-0.5, 5.5, -0.4, 3.4)
    pos = {}
    for S in GOOD:
        k = sum(1 for cl in CLASSES if cl <= S)
        same = sorted([T for T in GOOD if sum(1 for cl in CLASSES if cl <= T) == k], key=lambda T: sorted(T))
        i = same.index(S)
        pos[S] = (2.5 + (i - (len(same) - 1) / 2) * 1.75, 0.15 + 1.0 * k)
    for S in GOOD:
        for T in GOOD:
            if S < T and len([cl for cl in CLASSES if cl <= T]) == len([cl for cl in CLASSES if cl <= S]) + 1:
                b.segment(pos[S], pos[T], color="muted", width=0.5)
    for S in GOOD:
        b.label(pos[S], name(S), pos="center", size="scriptsize", halo=True)
    b.caption = "the $8$ sets $S$ with $f^{-1}(S) = g^{-1}(S)$"
