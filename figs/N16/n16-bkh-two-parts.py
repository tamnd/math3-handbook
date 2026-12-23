"""N16, Chapter 3, fig:bkh-two-parts. The doubling map on each half of [0, 1), and averages of x^2 along ten orbits.

An orbit in the left half is t/2 and an orbit in the right half is (1 + t)/2, where t runs through an orbit of the
doubling map given by random binary digits. The program checks the map at the first points and asserts that the
averages at N = 10^5 are within 0.01 of 1/12 and 7/12.
"""

import math
import random

from mhb.figlib import FULL, figure

N = 10 ** 5
KEEP = sorted({round(10 ** (k / 50)) for k in range(251)})


def step(x):
    return 2 * x % 0.5 if x < 0.5 else 0.5 + 2 * (x - 0.5) % 0.5


def averages(seed, half):
    w, s, out, keep = random.Random(seed).getrandbits(N + 53), 0.0, [], set(KEEP)
    bits = bin(w | 1 << (N + 53))[3:]
    old = None
    for n in range(N):
        t = int(bits[n:n + 40], 2) / 2 ** 40
        x = (half + t) / 2
        if n < 50:
            assert old is None or abs(step(old) - x) < 1e-9
            old = x
        s += x * x
        if n + 1 in keep:
            out.append((math.log10(n + 1), s / (n + 1)))
    return out


RUNS = [(half, averages(10 * half + seed, half)) for half in (0, 1) for seed in range(1, 6)]
for half, run in RUNS:
    assert abs(run[-1][1] - (1 / 12, 7 / 12)[half]) < 0.01

ALT = ("Left, four steep segments, two over the left half of the interval with values below one half and two over the "
       "right half with values above one half. Right, five curves that settle at 1/12 and five curves that settle at "
       "7/12, and a dashed line between them at 1/3 that no curve stays near.")


@figure("n16-bkh-two-parts", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.7), aspect="auto", alt=ALT)
def parts(a, b):
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="Tx", xticks=[0.5, 1], xticklabels=[r"\tfrac12", "1"], yticks=[0.5, 1],
           yticklabels=[r"\tfrac12", "1"], over=0.06)
    a.segment((0.5, 0), (0.5, 1), color="light", width=0.5)
    a.segment((0, 0.5), (1, 0.5), color="light", width=0.5)
    for k in range(4):
        base = 0 if k < 2 else 0.5
        a.segment((k / 4, base), ((k + 1) / 4, base + 0.5), color="accent", width=1.1)
    b.axes(0, 5.25, 0, 1, xlabel="N", ylabel="A_N f(x)", xticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"], yticks=[1 / 12, 1 / 3, 7 / 12, 1],
           yticklabels=[r"\tfrac1{12}", r"\tfrac13", r"\tfrac7{12}", "1"], over=0.0)
    for half, run in RUNS:
        b.polyline(run, color="accent" if half else "ink", width=0.7)
    b.segment((0, 1 / 3), (5, 1 / 3), color="muted", width=0.8, dash="dashed")
