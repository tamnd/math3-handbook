"""P3, Chapter 1, fig:pspace-opening. One question about a fair coin in the three models of Section 1.1.

The event is "the first head comes at an even place". (a) In the product model {0, 1}^N it is the set of the
branches of the binary tree that start with 01, 0001, 000001, ...; the tree is drawn to depth 4, with 1 for a head.
(b) In the model of binary digits it is the union of the intervals [2^{-k}, 2^{-k+1}) with k even, of total length
1/4 + 1/16 + ... = 1/3. (c) In a simulation with a fixed seed it is the running frequency over n runs. The program
checks that the tree branches and the intervals have the same mass 1/3 up to depth 40, and that the frequency at
n = 2000 is within four standard errors of 1/3.
"""

import random
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

DEPTH = 4

# (a) the prefixes of the event in the tree: k - 1 tails and then a head, with k even
tree_mass = sum(Fr(1, 2 ** k) for k in range(2, 41, 2))
# (b) the intervals [2^{-k}, 2^{-k+1}) with k even
ivs = [(Fr(1, 2 ** k), Fr(2, 2 ** k)) for k in range(2, 41, 2)]
digit_mass = sum(b - a for a, b in ivs)
assert tree_mass == digit_mass and abs(digit_mass - Fr(1, 3)) < Fr(1, 2 ** 40)

# (c) the running frequency over N runs, seed 1
N = 2000
rng = random.Random(1)
freq, hits = [], 0
for n in range(1, N + 1):
    k = 1
    while rng.getrandbits(1) == 0:
        k += 1
    hits += k % 2 == 0
    freq.append(hits / n)
assert abs(freq[-1] - 1 / 3) < 4 * (2 / 9 / N) ** 0.5

ALT = ("Three panels. (a) A binary tree of depth 4. The branches that begin with a tail and then a head, and the "
       "branch with three tails and then a head, are drawn in the accent. (b) The unit interval with the intervals "
       "from 1/4 to 1/2, from 1/16 to 1/8 and smaller ones near 0 drawn thick in the accent. (c) The running "
       "frequency of the event in 2000 simulated runs; it wanders at first and settles near the dashed line at 1/3.")


def node_x(level, j):
    return (j + 0.5) * 2 ** (DEPTH - level) - 0.5


def in_event(level, j):
    """Whether the node (level, j), the prefix of the binary digits of j, lies in the event."""
    bits = format(j, f"0{level}b") if level else ""
    first = bits.find("1")
    return first >= 0 and (first + 1) % 2 == 0


@figure("p3-pspace-opening", size=(FULL, 2.0), panels=3, share=False, aspect="auto", ratios=(1.1, 1, 1.1), alt=ALT)
def opening(a, b, c):
    for level in range(DEPTH):
        for j in range(2 ** level):
            x, y = node_x(level, j), -level
            for d in (0, 1):
                cj = 2 * j + d
                col = "accent" if in_event(level + 1, cj) else "muted"
                a.segment((x, y), (node_x(level + 1, cj), y - 1), color=col,
                          width=1.2 if col == "accent" else 0.5)
    for level in range(DEPTH + 1):
        for j in range(2 ** level):
            a.point((node_x(level, j), -level), color="accent" if in_event(level, j) else "ink", r=1.1)
    a.text((node_x(1, 0) - 1.2, -0.45), "0", pos="center", size="footnotesize")
    a.text((node_x(1, 1) + 1.2, -0.45), "1", pos="center", size="footnotesize")
    a.caption = r"the tree of $\{0,1\}^{\mathbb{N}}$"
    b.number_line(0, 1, 0.25, labels=False, over=0.05, arrows="")
    for x, t in [(0, "0"), (0.25, r"\tfrac14"), (0.5, r"\tfrac12"), (1, "1")]:
        b.label((x, 0), t, pos="below", size="footnotesize", gap=4)
    for lo, hi in ivs[:6]:
        b.segment((float(lo), 0), (float(hi), 0), color="accent", width=3.0)
    b.label((0.09, 0.02), r"\tfrac1{16}", pos="above", size="footnotesize", gap=4)
    b.view(-0.05, 1.05, -0.5, 0.5)
    b.caption = "binary digits in $[0, 1)$"
    # the axis of n is drawn in thousands, so that the overshoot of the axes is the same on both axes
    c.axes(0, N / 1000, 0, 1, xlabel="n", ylabel="", xticks=[1, 2], xticklabels=["1000", "2000"],
           yticks=[1 / 3, 0.5, 1], yticklabels=[r"\tfrac13", r"\tfrac12", "1"], origin=(0, 0), over=0.12)
    c.helper((0, 1 / 3), (N / 1000, 1 / 3))
    c.curve([((n + 1) / 1000, f) for n, f in enumerate(freq) if n % 4 == 0 or n < 50], color="accent", width=0.8)
    c.caption = "simulation, seed 1"
