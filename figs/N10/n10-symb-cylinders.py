"""N10, Chapter 8, fig:symb-cylinders. The cylinders of the sequence space of two symbols, drawn as pieces of the
Cantor set through the homeomorphism h(s) = sum 2 s_k 3^-(k+1) of thm:tych-cantor-cube.

The rows show the 2^n cylinders [w] of the words w of length n = 1, ..., 4, each as the interval of length 3^-n of
the Cantor set that h maps it onto. The cylinders of the sequence s = 0110 1001 ... are drawn in the accent. The
program checks that h maps each cylinder into its interval, that the intervals of a row are disjoint and nested in
those of the row above, and that two sequences in one cylinder of length n are at the distance at most 2^-(n-1) of
eq:symb-metric, while sequences in different cylinders of length n are at least 2^-(n-1) apart.
"""

import random

from n10symb import all_words, cantor_interval, wstr

from mhb.figlib import WIDE, figure

S = (0, 1, 1, 0, 1, 0, 0, 1)


def h(s):
    return sum(2 * x * 3.0 ** -(k + 1) for k, x in enumerate(s))


def dist(s, t):
    return sum(2.0 ** -i for i, (a, b) in enumerate(zip(s, t)) if a != b)


rng = random.Random(8)
for n in range(1, 5):
    ivs = sorted(cantor_interval(w) for w in all_words(n))
    assert all(b < c for (a, b), (c, d) in zip(ivs, ivs[1:]))
    for w in all_words(n):
        lo, hi = cantor_interval(w)
        if n > 1:
            plo, phi = cantor_interval(w[:-1])
            assert plo <= lo and hi <= phi
        for _ in range(20):
            s = w + tuple(rng.randint(0, 1) for _ in range(30))
            t = w + tuple(rng.randint(0, 1) for _ in range(30))
            assert lo <= h(s) <= hi
            assert dist(s, t) <= 2.0 ** -(n - 1)
            u = tuple(rng.randint(0, 1) for _ in range(n + 30))
            if u[:n] != w:
                assert dist(s, u) >= 2.0 ** -(n - 1)

ALT = ("Four rows of short bars, the stages of the middle-thirds Cantor set: two bars, four, eight and sixteen. "
       "The bars of the first three rows carry binary words, 0 and 1, then 00 to 11, then 000 to 111, in "
       "increasing order from left to right. In each row one bar is highlighted, nested in the highlighted bar "
       "above: the bars of the words 0, 01, 011 and 0110.")


@figure("n10-symb-cylinders", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def cylinders(c):
    c.view(-0.13, 1.02, -4.6, -0.55)
    for n in range(1, 5):
        y = -n
        c.text((-0.03, y), f"$n = {n}$", pos="left", size="scriptsize")
        for w in all_words(n):
            lo, hi = cantor_interval(w)
            on = w == S[:n]
            c.path([(lo, y), (hi, y)], color="accent" if on else "ink", width=3.0 if on else 2.2)
            if n <= 3:
                c.text(((lo + hi) / 2, y + 0.33), wstr(w), size="scriptsize",
                       color="accent" if on else "ink")
