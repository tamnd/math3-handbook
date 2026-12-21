"""A8, Chapter 6, fig:mck-clifford. The linear characters of V_4 and the action of S_4 on them.

The program builds S_4 as permutations composed from right to left, V_4 with t1 = (1 2)(3 4), t2 = (1 3)(2 4) and
t3 = (1 4)(2 3), and the characters mu_i with the kernel {1, t_i}. It computes g.mu(x) = mu(g^-1 x g) for all g in
S_4 and checks that the trivial character is fixed and that mu_1, mu_2, mu_3 form one orbit. It checks that the
inertia group of mu_1 has order 8, contains V_4 and (1 2), and is not abelian, that (1 2 3) sends mu_1 -> mu_3 ->
mu_2 -> mu_1, and that (1 2) fixes mu_1 and swaps mu_2 and mu_3.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

N = 4
G = list(itertools.permutations(range(N)))
E = tuple(range(N))


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))


def inv(p):
    out = [0] * N
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def perm(*cycs):
    p = list(range(N))
    for cyc in cycs:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a - 1] = b - 1
    return tuple(p)


T = [perm((1, 2), (3, 4)), perm((1, 3), (2, 4)), perm((1, 4), (2, 3))]
V = [E] + T
CHARS = [[1, 1, 1, 1]] + [[1] + [1 if j == i else -1 for j in range(3)] for i in range(3)]


def val(chi, x):
    return chi[V.index(x)]


def act(g, k):
    new = [val(CHARS[k], mul(mul(inv(g), x), g)) for x in V]
    return CHARS.index(new)


assert all(act(g, 0) == 0 for g in G)
assert {act(g, 1) for g in G} == {1, 2, 3}
STAB = [g for g in G if act(g, 1) == 1]
assert len(STAB) == 8 and set(V) <= set(STAB) and perm((1, 2)) in STAB
assert any(mul(a, b) != mul(b, a) for a in STAB for b in STAB)
c3, t = perm((1, 2, 3)), perm((1, 2))
assert [act(c3, k) for k in (1, 3, 2)] == [3, 2, 1]
assert [act(t, k) for k in (1, 2, 3)] == [1, 3, 2]

ALT = ("Left: a table of the four characters 1, mu 1, mu 2, mu 3 of V_4 at 1, (1 2)(3 4), (1 3)(2 4) and (1 4)(2 3). "
       "The row of 1 is all 1. The row of mu i has 1 at 1 and at the i-th double transposition, and -1 at the other "
       "two. Right: the character 1 as a dot marked fixed, and mu 1, mu 2, mu 3 at the corners of a triangle, with arcs for the "
       "3-cycle (1 2 3) from mu 1 to mu 3 to mu 2 and back, and a double arrow (1 2) between mu 2 and mu 3.")
HEAD = ["1", r"(1\ 2)(3\ 4)", r"(1\ 3)(2\ 4)", r"(1\ 4)(2\ 3)"]
NAMES = ["1", r"\mu_1", r"\mu_2", r"\mu_3"]


@figure("a8-mck-clifford", size=(FULL, 2.2), alt=ALT)
def clifford(c):
    x0, w, h = 0.9, 1.75, 0.6
    top = 4 * h
    for j, name in enumerate(HEAD):
        c.label((x0 + (j + 0.5) * w, top + 0.3), name, pos="center", size="footnotesize")
    for i, name in enumerate(NAMES):
        y = top - (i + 0.5) * h
        c.label((x0 - 0.2, y), name, pos="left", size="footnotesize")
        for j in range(4):
            v = CHARS[i][j]
            if v < 0:
                c.polygon([(x0 + j * w + 0.05, y - h / 2 + 0.05), (x0 + (j + 1) * w - 0.05, y - h / 2 + 0.05),
                           (x0 + (j + 1) * w - 0.05, y + h / 2 - 0.05), (x0 + j * w + 0.05, y + h / 2 - 0.05)],
                          color=None, fill=tint("accent", 0.82), layer=0)
            c.label((x0 + (j + 0.5) * w, y), str(v), pos="center", size="footnotesize")
    c.segment((x0, top), (x0 + 4 * w, top), color="muted", width=0.5)
    c.segment((x0, 0), (x0, top + 0.6), color="muted", width=0.5)
    cx, cy, r = 10.4, 1.2, 1.3
    ang = {1: 90, 2: 210, 3: 330}
    pts = {k: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for k, a in ang.items()}
    for a1, a0 in ((90, -30), (-30, -150), (-150, -270)):
        c.arc((cx, cy), r, a0 + 14, a1 - 14, color="accent", width=0.8, arrow="<-")
    p, q = pts[2], pts[3]
    c.arrow((p[0] + 0.35, p[1]), (q[0] - 0.35, q[1]), color="ink", width=0.6, both=True)
    c.label(((p[0] + q[0]) / 2, p[1]), r"(1\ 2)", pos="above", size="footnotesize")
    c.label((cx, cy + 0.25), r"(1\ 2\ 3)", pos="center", size="footnotesize", color="accent")
    for k, p in pts.items():
        c.label(p, NAMES[k], pos="center", size="footnotesize")
    c.point((cx + 2.4, cy + r - 0.25), color="ink")
    c.label((cx + 2.4, cy + r), "1", pos="center", size="footnotesize")
    c.text((cx + 2.4, cy + r - 0.55), "fixed", pos="center", size="footnotesize", color="muted")
