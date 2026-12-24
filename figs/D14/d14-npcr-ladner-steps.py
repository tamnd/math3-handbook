"""D14, Chapter 2, fig:npcr-ladner-steps. The function H in the model with palindromes.

The program computes the cost of each stage from the words that it compares: a word of length l costs 2^l steps, and
stage i ends at the first word on which P_i and S give different answers.
"""

import math

from mhb.figlib import FULL, figure


def words(n):
    return (format(k, f"0{n}b") for k in range(2**n)) if n else iter([""])


def in_model(w, bound):
    """Is w = v 0 1^|v| for a palindrome v with 1 <= |v| < bound?"""
    m = (len(w) - 1) // 2
    return len(w) % 2 == 1 and 1 <= m < bound and w[m:] == "0" + "1" * m and w[:m] == w[:m][::-1]


def cost(i):
    """The steps of stage i. For a short v the exponent H(|v|) is 1, so S contains v 0 1^|v|."""
    total = 0
    for n in range(2 * i + 2):
        for w in words(n):
            total += 2**n
            if in_model(w, i) != in_model(w, 10**9):
                assert w == "0" * (i + 1) + "1" * i
                return total
    raise AssertionError


COSTS = [cost(i) for i in range(1, 5)]
assert COSTS == [(4 ** (2 * i + 1) - 1) // 3 + 2 ** (3 * i + 1) for i in range(1, 5)] == [37, 469, 6485, 95_573]
JUMPS = [sum(COSTS[:k]) for k in range(1, 5)]
assert JUMPS == [37, 506, 6991, 102_564]
END = 6.0                                 # the axis ends at 10^6
assert sum(COSTS) + (4**11 - 1) // 3 + 2**16 > 10**END   # stage 5 is longer than the picture

ALT = ("A graph with five horizontal steps. The axis for n is logarithmic and goes from 1 to 10 to the power 6. H is 1 "
       "at the start and goes up by one at 37, 506, 6991 and 102564, so it is 5 at the right end. Dotted vertical lines "
       "join the jumps with their numbers on the axis.")


@figure("d14-npcr-ladner-steps", size=(FULL, 2.2), aspect="auto", alt=ALT)
def ladner_steps(c):
    logs = [math.log10(j) for j in JUMPS]
    c.axes(0, END, 0, 5.4, xlabel="n", ylabel="H(n)", xticks=[0, *logs, END], yticks=range(1, 6),
           xticklabels=["1", "37", "506", "6991", r"102\,564", "10^6"], zero="", over=0.15, origin=(0, 0))
    ends = [0, *logs, END]
    for i in range(5):
        c.segment((ends[i], i + 1), (ends[i + 1], i + 1), color="accent", width=1.4)
        c.point((ends[i], i + 1), color="accent", r=1.5)
        if i:
            c.segment((ends[i], 0), (ends[i], i + 1), color="muted", width=0.6, dash="dotted")
            c.point((ends[i], i), color="accent", hollow=True, r=1.5)
