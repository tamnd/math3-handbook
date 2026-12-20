"""F6, Chapter 11, fig:kan-induced. The induced S_3-set G ×_H X for H = {e, s} with s = (1 2), and X = {0, 1} with s acting as the swap.

(a) The 12 pairs (g, x), with one column for each g ∈ S_3 and the columns of each left coset g H side by side. A segment
joins the two pairs (g s, x) and (g, s · x) of one class. (b) The 6 classes [g, x] in 3 blocks, one for each coset g H,
and the action of t = (1 2 3), which moves each block to the next one. The program finds 6 classes of 2 pairs each, so
|G ×_H X| = [G : H] |X| = 3 · 2. For the trivial action of H on X it finds 6 classes in 2 orbits.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

G = [Perm(p) for p in permutations((1, 2, 3))]
e, s, t = Perm.identity(3), Perm((2, 1, 3)), Perm((2, 3, 1))
H = [e, s]
X = (0, 1)


def induced(act):
    """The classes of G × X under (g h, x) ~ (g, h · x), as a dict from each pair to its class (a frozenset)."""
    cls = {(g, x): {(g, x)} for g in G for x in X}
    for g in G:
        for h in H:
            for x in X:
                p, q = (g * h, x), (g, act(h, x))
                if cls[p] is not cls[q]:
                    merged = cls[p] | cls[q]
                    for r in merged:
                        cls[r] = merged
    return {p: frozenset(c) for p, c in cls.items()}


def swap(h, x):
    return x if h == e else 1 - x


def trivial(h, x):
    return x


for act in (swap, trivial):                                    # X is an H-set: e acts as 1 and s s = e
    assert all(act(e, x) == x and act(s, act(s, x)) == act(s * s, x) for x in X)
cls = induced(swap)
classes = set(cls.values())
assert len(G) * len(X) == 12 and len(classes) == 6 and all(len(c) == 2 for c in classes)
cosets = {frozenset(g * h for h in H) for g in G}
assert len(cosets) == 3 == len(G) // len(H)                    # [G : H] = 3, so 6 = 3 · 2


def act_on(g, c):
    """g · [g', x] = [g g', x], well defined on classes."""
    images = {cls[(g * g2, x)] for g2, x in c}
    assert len(images) == 1
    return images.pop()


for c in classes:                                              # free and transitive: each class goes to each other
    assert {act_on(g, c) for g in G} == classes
    assert sum(1 for g in G if act_on(g, c) == c) == 1         # the stabilizer is {e}
blocks = {cs: {cls[(g, x)] for g in cs for x in X} for cs in cosets}
assert all(len(b) == 2 for b in blocks.values())
reps = [e, t, t * t]                                           # one element of each coset
assert {frozenset(r * h for h in H) for r in reps} == cosets
for k, r in enumerate(reps):                                   # t sends [t^k, x] to [t^(k+1), x], block to block
    for x in X:
        assert act_on(t, cls[(r, x)]) == cls[(reps[(k + 1) % 3], x)]
cls = induced(trivial)
orbits = {frozenset(act_on(g, c) for g in G) for c in set(cls.values())}
assert len(set(cls.values())) == 6 and len(orbits) == 2
cls = induced(swap)

ALT = ("Left: twelve dots in two rows, x = 0 and x = 1, and six columns e, s, t, ts, t squared, t squared s, in three "
       "groups of two. In each group two segments cross and join the dots in pairs. Right: six dots in three boxes of "
       "two, labelled [e, 0], [e, 1], [t, 0], [t, 1], [t squared, 0] and [t squared, 1], with accent arrows from each "
       "box to the next and from the last back to the first.")

NAMES = {e: "e", s: "s", t: "t", t * s: "t s", t * t: "t^2", t * t * s: "t^2 s"}
ORDER = [e, s, t, t * s, t * t, t * t * s]
assert {frozenset((ORDER[2 * k], ORDER[2 * k + 1])) for k in range(3)} == cosets


@figure("f6-kan-induced", size=(FULL, 2.0), panels=2, alt=ALT)
def induced_fig(a, b):
    xs = [0.0, 0.45, 1.05, 1.5, 2.1, 2.55]
    at = {(g, x): (xs[i], 0.75 * x) for i, g in enumerate(ORDER) for x in X}
    for k in range(3):
        a.rounded_rect(xs[2 * k] - 0.2, -0.25, xs[2 * k + 1] + 0.2, 1.0, 0.08, color="muted")
    for g in G:                                               # the segment of each class from the pair with g s
        if ORDER.index(g) % 2 == 0:
            for x in X:
                a.segment(at[(g * s, x)], at[(g, swap(s, x))], color="accent")
    for (g, x), p in at.items():
        a.point(p)
    for i, g in enumerate(ORDER):
        a.label((xs[i], -0.45), NAMES[g], pos="center", size="scriptsize")
    for x in X:
        a.label((-0.45, 0.75 * x), f"x = {x}", pos="center", size="scriptsize", color="muted")
    a.caption = r"$G \times X$, $12$ pairs"
    d = Diagram(b, size="scriptsize")
    for k, r in enumerate(reps):
        b.rounded_rect(1.4 * k - 0.35, -0.25, 1.4 * k + 0.35, 1.0, 0.08, color="muted")
        for x in X:
            d.obj(f"{k}{x}", (1.4 * k, 0.75 * x), f"[{NAMES[r]}, {x}]")
    for k in range(2):
        for x in X:
            d.arr(f"{k}{x}", f"{k + 1}{x}", color="accent")
    d.arr("21", "01", r"t", bend=-0.15, side="right", color="accent")
    d.arr("20", "00", r"t", bend=0.15, color="accent")
    b.caption = r"$G \times_H X$, $6$ classes"
