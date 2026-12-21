"""A8, Chapter 6, fig:mck-formula. The subgroups in the Mackey formula and the path conjugate, restrict, induce.

The diagram is the same for all groups. The program checks the facts that it draws on the example of the book: G = S_4
and H = K = Y = <(1 2), (3 4)>. For each s in G it checks that K_s = K n sHs^-1 is a subgroup of K and of sHs^-1. For a
set S of representatives of the double cosets K s H it checks the degree count of the formula,
sum over s in S of [K : K_s] = [G : H], which is 6 = 1 + 4 + 1.
"""

import itertools

from mhb.figlib import FULL, figure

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


Y = {E, (1, 0, 2, 3), (0, 1, 3, 2), (1, 0, 3, 2)}
H = K = Y
for s in G:
    conj = {mul(mul(s, h), inv(s)) for h in H}
    ks = K & conj
    assert E in ks and all(mul(a, inv(b)) in ks for a in ks for b in ks)
    assert ks <= K and ks <= conj
seen, S = set(), []
for s in G:
    if s not in seen:
        S.append(s)
        seen |= {mul(mul(k, s), h) for k in K for h in H}
INDEX = [len(K) // len(K & {mul(mul(s, h), inv(s)) for h in H}) for s in S]
assert sorted(INDEX) == [1, 1, 4] and sum(INDEX) == len(G) // len(H)

ALT = ("A diagram of subgroups. G is at the top. Below it are H, its conjugate sHs^-1 and K, joined to G by grey "
       "lines. K_s is at the bottom, between sHs^-1 and K. Accent arrows go from H to sHs^-1, marked conjugate by s, "
       "from sHs^-1 down to K_s, marked Res, and from K_s up to K, marked Ind.")


@figure("a8-mck-formula", size=(FULL, 2.2), alt=ALT)
def formula(c):
    pos = {"G": (6.0, 3.6), "H": (0.8, 1.8), "sH": (5.0, 1.8), "K": (11.2, 1.8), "Ks": (8.1, 0.0)}
    names = {"G": "G", "H": "H", "sH": "sHs^{-1}", "K": "K", "Ks": r"K_s = K \cap sHs^{-1}"}
    for a in ("H", "sH", "K"):
        (x1, y1), (x2, y2) = pos[a], pos["G"]
        c.segment((x1 + 0.1 * (x2 - x1), y1 + 0.25), (x2 - 0.1 * (x2 - x1), y2 - 0.3), color="muted", width=0.6)

    def shrink(a, b, t=0.16):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        return (x1 + t * (x2 - x1), y1 + t * (y2 - y1)), (x2 - t * (x2 - x1), y2 - t * (y2 - y1))

    p, q = shrink("H", "sH", 0.2)
    c.arrow(p, q, color="accent", width=0.9)
    c.text(((p[0] + q[0]) / 2, p[1] + 0.35), "conjugate by s", pos="center", size="footnotesize", color="accent")
    p, q = shrink("sH", "Ks", 0.2)
    c.arrow(p, q, color="accent", width=0.9)
    c.label(((p[0] + q[0]) / 2 - 0.35, (p[1] + q[1]) / 2 - 0.25), r"\operatorname{Res}", pos="center", size="footnotesize",
            color="accent")
    p, q = shrink("Ks", "K", 0.2)
    c.arrow(p, q, color="accent", width=0.9)
    c.label(((p[0] + q[0]) / 2 + 0.35, (p[1] + q[1]) / 2 - 0.25), r"\operatorname{Ind}", pos="center", size="footnotesize",
            color="accent")
    for k, (x, y) in pos.items():
        c.label((x, y), names[k], pos="center", size="footnotesize")
