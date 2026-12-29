"""C17, Chapter 7, fig:lpcx-recursion. The sets R_k of the proof of the Kalai-Kleitman bound on a decagon.

The decagon has the vertices v_i = (sin(2 pi i/10), -cos(2 pi i/10)), so u = v_0 is at the bottom and w = v_5 at the
top, and the edge e_i joins v_i and v_{i+1}. R_k(x) is the set of edges that contain a vertex within distance k of x.
The program checks |R_0(u)| = 2, |R_1(u)| = 4, |R_2(u)| = 6, so k_u = 1 for floor(n/2) = 5, and k_u = 2 for the bound
7 of the exercise. It checks that R_2(u) and R_2(w) share exactly the two edges e_2 and e_7.
"""

import math

from mhb.figlib import figure

N = 10
V = [(math.sin(2 * math.pi * i / N), -math.cos(2 * math.pi * i / N)) for i in range(N)]
EDGES = [(i, (i + 1) % N) for i in range(N)]


def dist(i, j):
    return min((i - j) % N, (j - i) % N)


def R(x, k):
    return {e for e, (i, j) in enumerate(EDGES) if dist(x, i) <= k or dist(x, j) <= k}


def k_of(x, bound):
    k = 0
    while len(R(x, k + 1)) <= bound:
        k += 1
    return k


U, W = 0, 5
assert [len(R(U, k)) for k in range(3)] == [2, 4, 6]
assert k_of(U, N // 2) == 1 and k_of(W, N // 2) == 1 and k_of(U, 7) == 2
SHARED = R(U, 2) & R(W, 2)
assert SHARED == {2, 7} and R(U, 2) | R(W, 2) == set(range(N))

ALT = ("A regular decagon with the vertex u at the bottom and w at the top. The six edges nearest u are drawn "
       "thick in the accent colour and the six edges nearest w thick in black; the two edges that belong to both "
       "sets, one on each side, are thick and dashed.")


@figure("c17-lpcx-recursion", size=(3.2, 2.5), alt=ALT)
def recursion(a):
    a.view(-1.5, 1.5, -1.25, 1.25)
    a.region(V, color="accent", k=0.93)
    for e, (i, j) in enumerate(EDGES):
        if e in SHARED:
            a.segment(V[i], V[j], color="ink", width=1.6, dash="dashed")
        elif e in R(U, 2):
            a.segment(V[i], V[j], color="accent", width=1.8)
        else:
            a.segment(V[i], V[j], color="ink", width=1.6)
    for i in range(N):
        a.point(V[i], r=1.3)
    a.label(V[U], "u", pos="below", gap=4)
    a.label(V[W], "w", pos="above", gap=4)
    a.label((0.0, -0.5), r"R_2(u)", pos="center", color="accent")
    a.label((0.0, 0.5), r"R_2(w)", pos="center")
