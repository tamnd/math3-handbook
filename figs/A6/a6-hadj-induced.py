"""A6, Chapter 6, fig:hadj-induced. Ind from H = {e, (1 2)} to S_3 as three copies of V, one for each coset.

Three boxes stand for the copies g_i (x) V over the cosets H, (1 3)H and (2 3)H. A two-headed arrow labelled (1 3)
joins the first two, and a loop on the third is labelled (1 2), the element of H by which (1 3) acts there. The
program computes in S_3 with permutations of {1, 2, 3} (composition from right to left): the cosets, that the coset
gH is fixed by g(3), that (1 3) g_i = g_j h with the j and h shown, and that (1 3)(2 3) = (2 3)(1 2).
"""

from itertools import permutations

from mhb.figlib import FULL, figure

G = [dict(zip((1, 2, 3), p)) for p in permutations((1, 2, 3))]


def mul(f, g):                                       # f g: first g, then f
    return {i: f[g[i]] for i in (1, 2, 3)}


def swap(i, j):
    p = {1: 1, 2: 2, 3: 3}
    p[i], p[j] = j, i
    return p


E, S12, S13, S23 = swap(1, 1), swap(1, 2), swap(1, 3), swap(2, 3)
H = [E, S12]
REPS = [E, S13, S23]
assert [g[3] for g in REPS] == [3, 1, 2]
for g in G:                                          # g H is the coset of the representative with the same value at 3
    assert sum(1 for r in REPS if r[3] == g[3]) == 1
    assert all(mul(g, h)[3] == g[3] for h in H)


def act(g, i):                                       # g g_i = g_j h
    x = mul(g, REPS[i])
    j = next(j for j, r in enumerate(REPS) if r[3] == x[3])
    h = mul({v: k for k, v in REPS[j].items()}, x)
    assert h in H
    return j, h


assert act(S13, 0) == (1, E) and act(S13, 1) == (0, E) and act(S13, 2) == (2, S12)
assert mul(S13, S23) == mul(S23, S12)

ALT = ("Three rounded boxes in a row, labelled e tensor V, (1 3) tensor V and (2 3) tensor V, the copies of V over "
       "the three cosets H, (1 3) H and (2 3) H. A two-headed arrow in the accent colour labelled (1 3) joins the "
       "first two boxes. A loop over the third box is labelled (1 3) acts as (1 2) in H. Below: (1 3)(2 3) equals (2 "
       "3)(1 2).")


@figure("a6-hadj-induced", size=(FULL, 1.7), alt=ALT)
def induced(c):
    names = [r"e \otimes V", r"(1\,3) \otimes V", r"(2\,3) \otimes V"]
    cosets = ["H", r"(1\,3)H", r"(2\,3)H"]
    xs = [0.0, 2.4, 4.8]
    for x, nm, cs in zip(xs, names, cosets):
        c.rounded_rect(x - 0.8, -0.35, x + 0.8, 0.35, 0.12, color="ink", width=0.6)
        c.label((x, 0.0), nm, pos="center")
        c.label((x, -0.55), cs, pos="center", size="scriptsize", color="muted")
    c.arrow((0.85, 0.0), (1.55, 0.0), color="accent", width=0.9, both=True, label=r"(1\,3)", pos="above", at=0.5)
    c.arc((4.8, 0.42), 0.25, 20, 160, color="accent", width=0.8)
    c.arrow((4.8 + 0.25 * 0.94, 0.55 - 0.25 * 0.34), (4.8 + 0.2, 0.37), color="accent", width=0.8)
    c.label((4.8, 0.75), r"(1\,3) \text{ acts as } (1\,2) \in H", pos="above", size="scriptsize", color="accent")
    c.label((2.4, -1.0), r"(1\,3)(2\,3) = (2\,3)(1\,2)", pos="center", size="footnotesize")
