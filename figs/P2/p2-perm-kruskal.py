"""P2, Chapter 8, fig:perm-kruskal (06-perm-kruskal.md). Three groups of tomato yields and their pooled ranks.

The yields of ex:perm-three-groups were drawn once as normal values rounded to 0.1 (numpy generator, seed 81, means
20, 22 and 23.5, standard deviation 2). The left panel shows the yields by group, the right panel the ranks in the
pooled sample of 17, with the two values 24.3 sharing the rank 11.5. The program checks the rank sums 28, 53.5 and
71.5 and the Kruskal-Wallis statistic H = 6.987 without the tie correction (6.995 with it; 6.99 in the text).
"""

from mhb.figlib import FULL, figure, style

G = [[21.1, 21.6, 18.6, 21.0, 22.5, 20.1], [24.7, 24.3, 21.5, 23.3, 23.2], [26.2, 24.1, 19.9, 24.3, 24.9, 23.9]]
POOL = sorted(v for g in G for v in g)
N = len(POOL)


def midrank(v):
    lo = POOL.index(v)
    hi = lo + POOL.count(v)
    return (lo + 1 + hi) / 2


RANKS = [[midrank(v) for v in g] for g in G]
SUMS = [sum(r) for r in RANKS]
H = 12 / (N * (N + 1)) * sum(len(r) * (sum(r) / len(r) - (N + 1) / 2) ** 2 for r in RANKS)
assert SUMS == [28, 53.5, 71.5] and abs(H - 6.987) < 1e-3

ALT = ("Two panels with three columns of dots each, for Tom, Ana and Kenji. Left: the yields, from 18.6 to 26.2; "
       "Tom's values sit lower, between 18.6 and 22.5, and Ana's and Kenji's mostly between 23 and 26. Right: the "
       "ranks from 1 to 17, with short bars at the mean ranks 4.67, 10.70 and 11.92 and a dashed line at 9, the "
       "mean of all ranks.")
NAMES = [r"\text{Tom}", r"\text{Ana}", r"\text{Kenji}"]


@figure("p2-perm-kruskal", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def kw(a, b):
    a.axes(0.3, 3.7, 18, 27, xlabel="", ylabel=r"\text{yield}", xticks=[1, 2, 3], xticklabels=NAMES,
           yticks=[18, 20, 22, 24, 26], origin=(0.3, 18), zero="", over=0.3)
    b.axes(0.3, 3.7, 0, 18, xlabel="", ylabel=r"\text{rank}", xticks=[1, 2, 3], xticklabels=NAMES,
           yticks=[1, 5, 9, 13, 17], origin=(0.3, 0), zero="", over=0.4)
    b.segment((0.3, 9), (3.7, 9), color="muted", width=style.CTRL, dash="dashed")
    for i, (g, r) in enumerate(zip(G, RANKS)):
        for v, q in zip(g, r):
            a.point((i + 1, v), color="accent", r=1.8)
            b.point((i + 1, q), color="accent", r=1.8)
        m = sum(r) / len(r)
        b.segment((i + 0.75, m), (i + 1.25, m), color="ink", width=style.VECTOR)
        b.label((i + 1.25, m), f"{m:.2f}", pos="right", size="scriptsize")
