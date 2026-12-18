"""A5, Chapter 9, fig:quin-tower-fails. The derived series of S_5 stops at A_5.

Left: S_5, its derived subgroup A_5, and A_5' = A_5 above it, with 1 out of reach. Right: the fields E, E(sqrt
Delta) and F of the general quintic. The program builds S_5 as permutations of 0..4, computes the derived subgroup
of S_5 (order 60, the even permutations) and of A_5 (A_5 again), and checks the indices 2 and 60.
"""

import itertools

from mhb.figlib import FULL, figure

S5 = list(itertools.permutations(range(5)))


def mul(p, q):  # p after q
    return tuple(p[q[i]] for i in range(5))


def inv(p):
    r = [0] * 5
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens):
    g = {tuple(range(5))}
    frontier = list(g)
    while frontier:
        x = frontier.pop()
        for s in gens:
            y = mul(s, x)
            if y not in g:
                g.add(y)
                frontier.append(y)
    return g


def derived(G):
    return closure({mul(mul(inv(a), inv(b)), mul(a, b)) for a in G for b in G})


def sign(p):
    return (-1) ** sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j])


A5 = derived(S5)
assert len(A5) == 60 and A5 == {p for p in S5 if sign(p) == 1}
assert derived(A5) == A5
assert len(S5) // len(A5) == 2

ALT = ("Two columns joined by a double arrow. Left: S 5 at the bottom, A 5 above it with the edge labelled 2, and at "
       "the top the trivial group 1, joined to A 5 by a dashed edge labelled 60 and marked A 5 prime equals A 5. "
       "Right: the fields E at the bottom, E of root Delta above it with the edge labelled 2, and F at the top, "
       "joined by a dashed edge labelled 60.")


@figure("a5-quin-tower-fails", size=(4.6, 2.5), alt=ALT)
def tower(c):
    for x0, names in ((-1.6, (r"S_5", r"A_5", r"1")), (1.6, (r"E", r"E(\sqrt\Delta)", r"F"))):
        c.label((x0, 0), names[0], pos="center")
        c.label((x0, 1.2), names[1], pos="center")
        c.label((x0, 2.4), names[2], pos="center")
        c.segment((x0, 0.25), (x0, 0.95), color="muted", width=0.6)
        c.segment((x0, 1.45), (x0, 2.15), color="accent", width=0.8, dash="dashed")
        c.label((x0, 0.6), "2", pos="right", size="scriptsize", color="muted")
        c.label((x0, 1.8), "60", pos="right", size="scriptsize", color="accent")
    c.label((-1.6, 1.8), r"A_5' = A_5", pos="left", size="footnotesize", color="accent", gap=10)
    c.text((1.6, 1.8), "no radical step", pos="right", size="footnotesize", color="accent", gap=16)
    c.arrow((-0.9, 1.2), (0.8, 1.2), color="muted", both=True, width=0.5)
