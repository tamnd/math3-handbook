"""C9, Chapter 9, fig:zkpf-simulator. Real and simulated conversations of the proof for graph isomorphism.

G0 is the path 0-1-2-3 and G1 = sigma(G0) for sigma = (2, 0, 3, 1), as in the tests of examples/C9/zkproofs. The
verifier V* asks c = 1 exactly when the copy H contains the edge 01. The program lists the 12 copies of the path and
counts the views (H, c, psi) exactly: the 24 values of pi give the real views, and the kept tries of the simulator
give the simulated ones. It asserts that the two lists are equal, so the laws are equal. Then it runs 10000 real
rounds and 10000 simulated rounds with random.Random(9), counts them by the copy H, and asserts that each count is
within 5 standard deviations of 10000/12 and that the simulator needs about 2 tries on average.
"""

import math
import random
from collections import Counter
from itertools import permutations

from mhb.figlib import figure, style, tint

G0 = frozenset({(0, 1), (1, 2), (2, 3)})
SIGMA = (2, 0, 3, 1)


def apply(p, g):
    return frozenset(tuple(sorted((p[i], p[j]))) for i, j in g)


def after(p, q):
    """The permutation 'first q, then p', that is p o q."""
    return tuple(p[q[i]] for i in range(4))


G1 = apply(SIGMA, G0)
SIGMA_INV = tuple(SIGMA.index(i) for i in range(4))
PERMS = list(permutations(range(4)))
COPIES = sorted({apply(p, G0) for p in PERMS}, key=lambda g: sorted(g))
assert len(COPIES) == 12 and apply(SIGMA, G0) in COPIES


def ask(h):
    return 1 if (0, 1) in h else 0


def real_view(pi):
    h = apply(pi, G0)
    c = ask(h)
    psi = pi if c == 0 else after(pi, SIGMA_INV)
    assert apply(psi, (G0, G1)[c]) == h
    return (h, c, psi)


REAL = Counter(real_view(pi) for pi in PERMS)
SIM = Counter()
for c in (0, 1):
    for psi in PERMS:
        h = apply(psi, (G0, G1)[c])
        if ask(h) == c:
            SIM[(h, c, psi)] += 1
assert REAL == SIM and sum(SIM.values()) == 24 and set(REAL.values()) == {1}
assert sum(1 for h in COPIES if ask(h)) == 6

RNG = random.Random(9)
N = 10000
real_counts, sim_counts, tries = Counter(), Counter(), 0
for _ in range(N):
    real_counts[real_view(PERMS[RNG.randrange(24)])[0]] += 1
    while True:
        tries += 1
        c = RNG.randrange(2)
        h = apply(PERMS[RNG.randrange(24)], (G0, G1)[c])
        if ask(h) == c:
            sim_counts[h] += 1
            break
MEAN = N / 12
SD = math.sqrt(N * (1 / 12) * (11 / 12))
for counts in (real_counts, sim_counts):
    assert sum(counts.values()) == N
    assert all(abs(counts[h] - MEAN) < 5 * SD for h in COPIES)
assert 1.9 < tries / N < 2.1

ALT = ("A bar chart with 12 pairs of bars, one pair for each copy of the path on four vertices. In each pair the left "
       "bar counts real conversations and the right bar simulated ones, out of 10000 each. All bars are near a dashed "
       "line at 833. The six copies on the right contain the edge 01, and for them the verifier asks c = 1.")


@figure("c9-zkpf-simulator", size=(5.3, 2.1), aspect="auto", alt=ALT)
def simulator(c):
    order = sorted(COPIES, key=lambda g: (ask(g), sorted(g)))
    c.view(-2.6, 13.2, -230, 1080)
    for i, h in enumerate(order):
        for k, (counts, fill) in enumerate(((real_counts, tint("accent", 0.35)), (sim_counts, "white"))):
            x = i + 0.12 + 0.38 * k
            y = counts[h]
            c.polygon([(x, 0), (x + 0.36, 0), (x + 0.36, y), (x, y)], fill=fill, color="accent", width=style.CONSTR)
    c.segment((0, 0), (12, 0), width=style.AXIS)
    c.segment((0, MEAN), (12, MEAN), color="ink", width=style.CTRL, dash="dashed")
    c.segment((0, 0), (0, 1000), width=style.AXIS)
    for y in (0, 500, 1000):
        c.segment((-0.15, y), (0, y), width=style.AXIS)
        c.label((0, y), str(y), pos="left", size="footnotesize", gap=3)
    c.text((3, 0), "c = 0", pos="below", size="footnotesize", gap=4)
    c.text((9, 0), "c = 1", pos="below", size="footnotesize", gap=4)
    c.segment((6, -20), (6, 1000), color="muted", width=style.CONSTR, dash="dotted")
    c.polygon([(12.25, 930), (12.55, 930), (12.55, 1010), (12.25, 1010)], fill=tint("accent", 0.35), color="accent",
              width=style.CONSTR)
    c.text((12.6, 970), "real", pos="right", size="footnotesize")
    c.polygon([(12.25, 780), (12.55, 780), (12.55, 860), (12.25, 860)], fill="white", color="accent",
              width=style.CONSTR)
    c.text((12.6, 820), "simulated", pos="right", size="footnotesize")
