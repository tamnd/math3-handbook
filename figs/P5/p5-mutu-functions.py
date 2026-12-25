"""P5, Chapter 2, fig:mutu-functions. The information of all 256 Boolean functions of three noisy bits.

X^3 is uniform on the words of three bits, and Y^3 is X^3 with independent noise p = 0.1. The program computes
I(f(X^3); Y^3) for every function f, checks the values of the chapter, and draws one dot for each pair of the number
of words with f = 1 and the value.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

P = 0.1
WORDS = list(itertools.product((0, 1), repeat=3))
W = np.array([[np.prod([P if a != b else 1 - P for a, b in zip(x, y)]) for y in WORDS] for x in WORDS])


def h(t):
    t = np.clip(t, 1e-300, 1)
    s = np.clip(1 - t, 1e-300, 1)
    return -t * np.log2(t) - s * np.log2(s)


def value(f):
    f = np.asarray(f, float)
    return float(h(f.mean()) - h(f @ W).mean())   # Y^3 is uniform, and f @ W is the chance of f = 1 for each y


ALL = {f: value(f) for f in itertools.product((0, 1), repeat=8)}
assert len(ALL) == 256
BIT = float(1 - h(P))
BOUND = (1 - 2 * P) ** 2
top = max(ALL.values())
assert np.isclose(top, BIT) and np.isclose(BIT, 0.531, atol=5e-4) and np.isclose(BOUND, 0.64)
assert sum(np.isclose(v, top) for v in ALL.values()) == 6
assert np.isclose(max(v for v in ALL.values() if v < top - 1e-9), 0.4572, atol=6e-5)
majority = tuple(int(sum(w) >= 2) for w in WORDS)
product = tuple(w[0] * w[1] for w in WORDS)
parity = tuple(sum(w) % 2 for w in WORDS)
assert np.allclose([ALL[majority], ALL[product], ALL[parity]], [0.4572, 0.3975, 0.1984], atol=6e-5)
DOTS = sorted({(sum(f), round(max(v, 0.0), 9)) for f, v in ALL.items()})

ALT = ("Dots over the numbers 0 to 8. At 0 and 8 there is one dot at the height 0. The highest dot is at 4, on the dashed "
       "line at 0.531. Under it at 4 are more dots, the highest at 0.457 for the majority and the lowest at 0.198 for the "
       "parity. A line at 0.64 is above all dots.")


@figure("p5-mutu-functions", size=(FULL, 2.4), aspect="auto", alt=ALT)
def functions(c):
    c.axes(0, 9.6, 0, 0.72, xlabel="", ylabel="", xticks=range(9), yticks=[0.2, 0.4, 0.6], over=0.04,
           origin=(-0.5, 0), zero="")
    c.segment((-0.5, 0), (0, 0), color="ink", width=0.5)
    c.segment((-0.5, BIT), (9.6, BIT), color="muted", width=0.8, dash="dashed")
    c.segment((-0.5, BOUND), (9.6, BOUND), color="ink", width=0.8)
    for x, y in DOTS:
        c.point((x, y), color="accent", r=1.9)
    c.label((8.2, BOUND), "(1 - 2p)^2 = 0.64", pos="above", size="footnotesize")
    c.label((8.2, BIT), "1 - h(p) = 0.531", pos="below", size="footnotesize")
    c.label((4, ALL[majority]), "\\text{majority}", pos="right", size="footnotesize", gap=5)
    c.label((4, ALL[parity]), "\\text{parity}", pos="right", size="footnotesize", gap=5)
    c.label((4, BIT), "x_i", pos="above", size="footnotesize", gap=4)
