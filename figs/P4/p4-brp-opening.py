"""P4, Chapter 8, fig:brp-opening. Lotka's law, and three simulated families.

The families come one after the other from one numpy generator. The seed is the first one for which the three trees
are large enough to read and small enough to draw: two of them die out after at least two generations, and the third
one is alive in generation 6 with at most 9 men in each generation.
"""

import numpy as np

from _brp import bar, layout, lotka
from mhb.figlib import FULL, figure

GEN = 6
LAW = lotka()
assert abs(LAW[0] - 0.4981) < 5e-5 and np.all(np.diff(LAW) < 0)


def family(rng):
    """The children of each man up to generation GEN, or None if a generation has more than 9 men."""
    children, level, n = {0: []}, [0], 1
    for _ in range(GEN):
        new = []
        for v in level:
            for _ in range(rng.choice(11, p=LAW)):
                children[v].append(n)
                children[n] = []
                new.append(n)
                n += 1
        if len(new) > 9:
            return None
        level = new
    return children


def three(seed):
    rng, out = np.random.default_rng(seed), []
    for _ in range(3):
        c = family(rng)
        if c is None:
            return None
        out.append(c)
    depth = [max(layout(c)[1].values()) for c in out]
    ok = all(2 <= d < GEN for d in depth[:2]) and depth[2] == GEN and 9 <= len(out[2]) <= 26
    return out if ok else None


SEED = next(s for s in range(100000) if three(s))
FAMILIES = three(SEED)
DEPTH = [max(layout(c)[1].values()) for c in FAMILIES]

if __name__ == "__main__":
    print("seed", SEED, "men", [len(c) for c in FAMILIES], "last generation", DEPTH)

ALT = ("Two panels. (a) Eleven bars for 0 to 10 sons. The bar at 0 is almost one half, and each next bar is lower. "
       "(b) Three trees that grow downward from one founder each, on seven levels marked 0 to 6. The first two trees "
       "end before the level 6, and the third one reaches it.")


@figure("p4-brp-opening", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(1.0, 1.25), alt=ALT)
def opening(a, b):
    a.axes(-0.7, 11.1, 0, 0.5, xlabel="k", ylabel="p_k", xticks=list(range(0, 11, 2)), yticks=[0.1, 0.2, 0.3, 0.4, 0.5],
           over=0.06, origin=(-0.7, 0))
    for k, p in enumerate(LAW):
        bar(a, k - 0.36, k + 0.36, float(p), "series1", k=0.5)
    a.caption = "fraction of boys with $k$ sons"
    left = 0.0
    for c, col in zip(FAMILIES, ("series2", "series4", "series1")):
        x, gen = layout(c)
        for v, kids in c.items():
            for w in kids:
                b.path([(left + x[v], -gen[v]), (left + x[w], -gen[w])], color=col, width=0.6)
        for v in c:
            b.point((left + x[v], -gen[v]), color=col, r=1.6)
        left += max(x.values()) + 2.2
    for g in range(GEN + 1):
        b.label((-1.0, -g), str(g), pos="left", size="footnotesize", color="muted")
    b.caption = "three families, generations 0 to 6"
