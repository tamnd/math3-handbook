"""G17, Chapter 1, fig:wmet-balls.

The balls of radius 3 about 1 in the plane group Z^2 and in the free group F_2, each drawn from the elements that a
breadth-first search finds. In the tree each step is half as long as the step before
it, so no two edges meet.
"""

from mhb.figlib import FULL, figure, tint

R = 3
STEPS = {"a": (1, 0), "b": (0, 1), "A": (-1, 0), "B": (0, -1)}
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def free_ball(n):
    ball, sphere = [""], [""]
    for _ in range(n):
        sphere = [w + s for w in sphere for s in STEPS if not w or INV[w[-1]] != s]
        ball += sphere
    return ball


FIRST = R / (2 - 2.0 ** (1 - R))   # the length of the first step in the tree: both pictures are 2R wide


def place(w):
    x = y = 0.0
    for k, s in enumerate(w):
        x, y = x + STEPS[s][0] * FIRST * 2.0 ** -k, y + STEPS[s][1] * FIRST * 2.0 ** -k
    return x, y


PLANE = [(p, q) for p in range(-R, R + 1) for q in range(-R, R + 1) if abs(p) + abs(q) <= R]
TREE = free_ball(R)
assert len(PLANE) == 2 * R * R + 2 * R + 1 == 25
assert len(TREE) == 2 * 3 ** R - 1 == 53
assert len({place(w) for w in TREE}) == len(TREE)
SHADE = [0.0, 0.15, 0.35, 0.55]

ALT = ("Two panels of dots joined by lines. On the left, a square grid cut to a diamond with 25 dots. On the right, a "
       "cross whose four arms branch into smaller crosses twice, with 53 dots. In both the middle dot is large, and "
       "the dots get lighter with the distance from it.")


@figure("g17-wmet-balls", size=(FULL, 2.7), panels=2, alt=ALT)
def balls(a, b):
    for p, q in PLANE:
        for r in ((p + 1, q), (p, q + 1)):
            if r in PLANE:
                a.path([(p, q), r], color="muted", width=0.6)
    for p, q in PLANE:
        d = abs(p) + abs(q)
        a.point((p, q), r=4.2 if d == 0 else 2.6, color=tint("accent", SHADE[d]))
    for w in TREE[1:]:
        b.path([place(w[:-1]), place(w)], color="muted", width=0.6)
    for w in TREE:
        b.point(place(w), r=4.2 if not w else 2.6, color=tint("accent", SHADE[len(w)]))
    a.label((0, 0), "1", pos=45, size="footnotesize", gap=4.5)
    b.label((0, 0), "1", pos=45, size="footnotesize", gap=4.5)
    a.label((1, 0), "(1, 0)", pos=45, size="scriptsize", gap=3.0)
    a.label((0, 1), "(0, 1)", pos=45, size="scriptsize", gap=3.0)
    b.label((FIRST, 0), "a", pos=45, size="footnotesize", gap=3.0)
    b.label((0, FIRST), "b", pos=45, size="footnotesize", gap=3.0)
    a.caption = r"$\mathbb{Z}^2$, radius $3$"
    b.caption = "$F_2$, radius $3$"
