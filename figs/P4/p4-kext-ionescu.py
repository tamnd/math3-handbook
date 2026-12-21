"""P4, Chapter 1, fig:kext-ionescu. The kernels of Polya's urn as a tree of three draws.

No random numbers. The urn starts with one red and one black ball, 1 is red, and after the draws x_0, ..., x_n the
next draw is red with the probability (1 + x_0 + ... + x_n) / (n + 3). Panel (a) draws the tree of the first three
draws, with the probability of each step given the past on its edge. Panel (b) draws the probabilities of the eight
leaves as bars. The program computes them in exact fractions and checks that 111 and 000 get 1/4, the other six get
1/12, and the eight add up to 1.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure


def step(past, x):
    red = Fraction(1 + sum(past), len(past) + 2)
    return red if x == 1 else 1 - red


LEAVES = {}
for seq in product((1, 0), repeat=3):
    p = Fraction(1)
    for n, x in enumerate(seq):
        p *= step(seq[:n], x)
    LEAVES["".join(map(str, seq))] = p
assert LEAVES["111"] == LEAVES["000"] == Fraction(1, 4)
assert all(v == Fraction(1, 12) for k, v in LEAVES.items() if k not in ("111", "000"))
assert sum(LEAVES.values()) == 1


def frac(f):
    return r"\tfrac{%d}{%d}" % (f.numerator, f.denominator)


ALT = ("Two panels. (a) A tree that branches three times, with 1 on the upper and 0 on the lower branch of each "
       "split, and a fraction on each edge; the first split has one half on both edges. (b) Eight bars for the "
       "sequences 111 to 000: the bars of 111 and 000 have the height one quarter, and the six others one twelfth.")


@figure("p4-kext-ionescu", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(1.25, 1), alt=ALT)
def ionescu(a, b):
    a.view(-0.3, 3.9, -0.2, 8.2)
    pos = {(): (0.0, 4.0)}
    for k in range(1, 4):
        for seq in product((1, 0), repeat=k):
            px, py = pos[seq[:-1]]
            gap = 4.0 / 2 ** (k - 1)
            y = py + (gap / 2 if seq[-1] == 1 else -gap / 2)
            pos[seq] = (float(k), y)
            a.segment((px, py), (k, y), color="muted", width=0.6)
            a.label(((px + k) / 2, (py + y) / 2), frac(step(seq[:-1], seq[-1])),
                    pos="above" if seq[-1] == 1 else "below", size="tiny", gap=1.2)
    for seq, p in pos.items():
        a.point(p, color="accent", r=1.3)
        if len(seq) == 3:
            a.label(p, r"\mathrm{" + "".join(map(str, seq)) + "}", pos="right", size="scriptsize")
    a.caption = r"the steps $P_n(x_0, \ldots, x_n, \cdot)$"
    b.axes(0, 8.4, 0, 0.3, xlabel="", ylabel="", xticks=(), yticks=[1 / 12, 1 / 4],
           yticklabels=[r"\tfrac{1}{12}", r"\tfrac14"], over=0.02)
    for i, (k, v) in enumerate(LEAVES.items()):
        x = i + 0.6
        b.region([(x - 0.35, 0), (x + 0.35, 0), (x + 0.35, float(v)), (x - 0.35, float(v))], color="accent",
                 edge="accent", width=0.4)
        b.label((x, 0), r"\mathrm{" + k + "}", pos="below", size="tiny", gap=2.0)
    b.caption = r"the eight leaves"
