"""F9, Chapter 5, fig:fnam-nice-name. A nice name for a subset of omega: one antichain for each number."""

from itertools import product

from mhb.figlib import FULL, figure

DEPTH = 4
NODES = ["".join(s) for n in range(DEPTH + 1) for s in product("01", repeat=n)]
PATH = "0110"
CHAINS = [["00", "011", "10"], ["00", "010", "110"], ["01", "100", "111"]]
for chain in CHAINS:
    assert not any(p != q and q.startswith(p) for p in chain for q in chain)
MEETS = [[p for p in chain if PATH.startswith(p)] for chain in CHAINS]
assert MEETS == [["011"], [], ["01"]]

ALT = ("Three copies of the binary tree of depth 4, with the same coloured path from the top to the bottom. In each tree "
       "three nodes have rings and form an antichain: C_0, C_1 and C_2. In the first and the third tree one of the rings "
       "is on the path and is filled. In the second tree no ring is on the path. Below the trees: 0 in, 1 not in, "
       "2 in.")


def place(s):
    return sum((1 if b == "1" else -1) * 1.0 / 2 ** k for k, b in enumerate(s)), -0.72 * len(s)


@figure("f9-fnam-nice-name", size=(FULL * 0.9, 1.9), alt=ALT)
def nice(c):
    for n, (chain, met) in enumerate(zip(CHAINS, MEETS)):
        dx = 4.6 * n

        def at(s):
            x, y = place(s)
            return dx + x, y

        for s in NODES[1:]:
            on = PATH.startswith(s)
            c.segment(at(s[:-1]), at(s), color="accent" if on else "muted", width=1.8 if on else 0.5)
        for p in chain:
            hit = p in met
            c.circle(at(p), 0.16, color="accent" if hit else "ink", width=1.0, fill="accent" if hit else "white")
        c.label((dx - 1.2, -0.25), f"C_{n}", pos="center", size="footnotesize")
        c.label((dx, -0.72 * DEPTH), rf"{n} \in \nu_G" if met else rf"{n} \notin \nu_G", pos="below",
                size="footnotesize", color="accent" if met else "muted", gap=8)
