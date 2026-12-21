"""P3, Chapter 10, fig:mart-filtration. Three tosses of a coin and the information after each toss.

Panel (a) draws the binary tree of three tosses, with the time k = 0, 1, 2, 3 on the levels. Panel (b) draws the
eight outcomes in a row four times; on row k the boxes group the outcomes that agree in the first k tosses, which
are the cells of the partition that generates F_k. The program checks that each row refines the row above it.
"""

import itertools

from mhb.figlib import FULL, figure

OUT = ["".join(t) for t in itertools.product("HT", repeat=3)]


def cells(k):
    groups = {}
    for i, w in enumerate(OUT):
        groups.setdefault(w[:k], []).append(i)
    return list(groups.values())


for k in range(1, 4):
    for c in cells(k):
        assert any(set(c) <= set(d) for d in cells(k - 1))

ALT = ("Two panels. (a) A binary tree that branches three times, with H on the upper branches and T on the lower "
       "branches, ending in eight leaves. (b) Four rows of the eight outcomes HHH to TTT: the top row is one box "
       "around all eight, the next rows split it into 2, 4 and 8 boxes.")


@figure("p3-mart-filtration", size=(FULL, 2.1), panels=2, share=False, aspect="auto", ratios=(1, 1.4), alt=ALT)
def filtration(a, b):
    a.view(-0.4, 3.9, 1.0, 5.7)
    pos = {"": (0, 3.5)}
    for k in range(1, 4):
        for w in sorted({o[:k] for o in OUT}):
            parent = pos[w[:-1]]
            step = 4 / 2 ** k
            y = parent[1] + (step / 2 if w[-1] == "H" else -step / 2)
            pos[w] = (k, y)
            a.segment(parent, pos[w], color="muted", width=0.6)
            if k < 3:
                a.label(((parent[0] + k) / 2, (parent[1] + y) / 2), r"\mathrm{" + w[-1] + "}",
                        pos="above" if w[-1] == "H" else "below", size="scriptsize")
    for w, p in pos.items():
        a.point(p, color="series1", r=1.5)
        if len(w) == 3:
            a.label(p, r"\mathrm{" + w + "}", pos="right", size="scriptsize")
    for k in range(4):
        a.label((k, 1.4), f"k = {k}", pos="below", size="scriptsize")
    a.caption = r"the tree of three tosses"
    b.view(-1.2, 8.2, -0.5, 4.2)
    for k in range(4):
        y = 3.5 - k
        for c in cells(k):
            b.rounded_rect(c[0] + 0.05, y - 0.35, c[-1] + 0.95, y + 0.35, 0.12, color="series" + str(k + 1),
                           width=0.8)
        for i, w in enumerate(OUT):
            b.label((i + 0.5, y), r"\mathrm{" + r"\kern0.3pt ".join(w) + "}", pos="center", size="tiny")
        b.label((-0.1, y), r"\mathcal{F}_" + str(k), pos="left", size="footnotesize")
    b.caption = r"the partitions that generate $\mathcal{F}_0, \ldots, \mathcal{F}_3$"
