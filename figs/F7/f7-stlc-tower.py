"""F7, Chapter 2, fig:stlc-tower. The terms T_k = 2 2 ... 2 (k numerals) and the size of their normal forms.

T_k reduces to the numeral of 2↑↑k (2↑↑1 = 2 and 2↑↑(k+1) = 2^(2↑↑k)). The bars give the number of decimal digits of
2↑↑k for k = 1, ..., 5 on a logarithmic scale, computed here with Python integers. The size of T_k is 8k - 1 nodes.
For k = 1, 2, 3 the program reduces T_k in normal order with f7kit and checks the 0, 6 and 42 steps and the normal
forms, the numerals 2, 4 and 16; the steps of the strategy of the proof, 0, 5 and 24, are those that
ExampleWeakNormalize of examples/F7/stlc prints.
"""

import math
import sys

from f7kit import parse, reduce

from mhb.figlib import FULL, figure

sys.set_int_max_str_digits(30000)

TWO = "(λf.λx.f(fx))"


def size(t):
    return 1 if t[0] == "var" else 1 + size(t[1]) if t[0] == "lam" else 1 + size(t[1]) + size(t[2])


def numeral(t):
    """The n of a Church numeral λf.λx.f(...(fx)) (f7kit terms with de Bruijn indices)."""
    assert t[0] == "lam" and t[1][0] == "lam"
    b, n = t[1][1], 0
    while b[0] == "app":
        b, n = b[2], n + 1
    return n


def tower(k):
    return 2 if k == 1 else 2 ** tower(k - 1)


K = [1, 2, 3, 4, 5]
DIGITS = [len(str(tower(k))) for k in K]
assert DIGITS == [1, 1, 2, 5, 19729]
SIZES = []
NORMAL = {}
for k in K:
    t = parse(" ".join([TWO] * k))
    SIZES.append(size(t))
    if k <= 3:
        trace, done = reduce("normal", t, 100)
        assert done and numeral(trace[-1]) == tower(k)
        NORMAL[k] = len(trace) - 1
assert SIZES == [8 * k - 1 for k in K] == [7, 15, 23, 31, 39]
assert NORMAL == {1: 0, 2: 6, 3: 42}
PROOF = {1: 0, 2: 5, 3: 24}   # the steps of the strategy of the proof, from ExampleWeakNormalize

H = 2.1
X0, STEP, BAR = 1.05, 0.95, 0.42
Y0, TOP, BASE = 0.72, H - 0.2, -0.4   # the baseline of the bars is at log10(digits) = -0.4
SCALE = (TOP - Y0) / (math.log10(20000) - BASE)
ALT = ("A bar chart with five bars, for k from 1 to 5, of the number of decimal digits of 2 tower k on a "
       "logarithmic scale from 1 to 10 to the 4: 1, 1, 2, 5 and 19729 digits. Below the bars, the size of T k: 7, "
       "15, 23, 31 and 39 nodes, and the steps of the strategy of the proof and of normal order: 0 and 0, 5 and 6, "
       "24 and 42, and no steps for k = 4 and 5.")


def y_of(d):
    return Y0 + (math.log10(d) - BASE) * SCALE


@figure("f7-stlc-tower", size=(FULL, H), alt=ALT)
def tower_fig(c):
    c.view(0, FULL, 0, H)
    xa = X0 - 0.4
    c.segment((xa, Y0), (FULL - 0.05, Y0), color="ink", width=0.5)
    c.segment((xa, Y0), (xa, TOP + 0.05), color="ink", width=0.5)
    for e in range(5):
        y = y_of(10 ** e)
        c.tick((xa, y), direction=(1, 0))
        c.label((xa - 0.04, y), "1" if e == 0 else ("10" if e == 1 else f"10^{e}"), pos="left", size="footnotesize",
                gap=0)
    c.text((xa - 0.04, TOP + 0.1), "digits", pos="left", size="footnotesize", color="muted", gap=0)
    for i, k in enumerate(K):
        x = X0 + STEP * i
        top = y_of(DIGITS[i])
        c.rounded_rect(x - BAR / 2, Y0, x + BAR / 2, top, 0.0, color="accent", width=0.5, fill="accent")
        c.label((x, top + 0.1), str(DIGITS[i]), pos="center", size="footnotesize")
        c.label((x, Y0 - 0.13), f"T_{k}", pos="center", size="footnotesize")
        c.label((x, Y0 - 0.36), str(SIZES[i]), pos="center", size="footnotesize")
        if k in NORMAL:
            c.label((x, Y0 - 0.58), f"{PROOF[k]}/{NORMAL[k]}", pos="center", size="footnotesize")
    c.text((0.02, Y0 - 0.36), "nodes", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((0.02, Y0 - 0.58), "steps", pos="right", size="footnotesize", color="muted", gap=0)
