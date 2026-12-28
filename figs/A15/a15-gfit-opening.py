"""A15, Chapter 7, fig:gfit-opening. S_4 cut into the cosets of V_4, and S_5 cut into the cosets of A_5.

The program finds the cosets and the elements that commute with the whole normal subgroup."""

from itertools import permutations

from mhb.figlib import FULL, figure, tint


def mul(g, h):
    return tuple(g[i] for i in h)


def even(g):
    return sum(g[i] > g[j] for i in range(len(g)) for j in range(i + 1, len(g))) % 2 == 0


def cosets(group, sub):
    out, seen = [], set()
    for g in [tuple(range(len(group[0]))), *group]:
        if g not in seen:
            c = sorted(mul(g, h) for h in sub)
            seen |= set(c)
            out.append(c)
    return out


def centralizer(group, sub):
    return {g for g in group if all(mul(g, h) == mul(h, g) for h in sub)}


S4, S5 = list(permutations(range(4))), list(permutations(range(5)))
E4, E5 = tuple(range(4)), tuple(range(5))
V4 = [g for g in S4 if even(g) and mul(g, g) == E4]
A5 = [g for g in S5 if even(g)]
B4, B5 = cosets(S4, V4), cosets(S5, A5)
C4, C5 = centralizer(S4, V4), centralizer(S5, A5)
assert len(V4) == 4 and len(B4) == 6 and all(len(b) == 4 for b in B4) and C4 == set(V4)
assert len(A5) == 60 and len(B5) == 2 and all(len(b) == 60 for b in B5) and C5 == {E5}

ALT = ("Two panels. Left: the 24 elements of S4 as six blocks of four dots in two rows of three. The first block is shaded and "
       "has the label V4, and its four dots are large. All other dots are small. Right: the 120 elements of S5 as two blocks of "
       "60 dots. The left block is shaded and has the label A5. One dot in its upper left corner is large, all other dots are "
       "small.")


def block(c, box, dots, cols, large, name):
    x0, y0, x1, y1 = box
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink", width=0.8, fill=tint("accent", 0.8) if name else None)
    rows = -(-len(dots) // cols)
    dots = sorted(dots, key=lambda g: (g not in large, g))
    small, big = [], []
    for k, g in enumerate(dots):
        i, j = k % cols, k // cols
        p = (x0 + (x1 - x0) * (i + 0.5) / cols, y1 - (y1 - y0) * (j + 0.5) / rows)
        (big if g in large else small).append(p)
    c.scatter(small, color="muted", r=1.0)
    for p in big:
        c.point(p, color="accent", r=2.8)
    if name:
        c.label(((x0 + x1) / 2, y1), name, pos="above", color="accent")


@figure("a15-gfit-opening", size=(FULL, 2.3), panels=2, alt=ALT)
def opening(a, b):
    for k, bl in enumerate(B4):
        x, y = 1.6 * (k % 3), 1.6 * (1 - k // 3)
        block(a, (x, y, x + 1.35, y + 1.35), bl, 2, C4, "V_4" if k == 0 else None)
    a.caption = "$|S_4| = 24$"
    for k, bl in enumerate(B5):
        x = 2.4 * k
        block(b, (x, 0, x + 2.15, 2.95), bl, 6, C5, "A_5" if k == 0 else None)
    b.caption = "$|S_5| = 120$"
