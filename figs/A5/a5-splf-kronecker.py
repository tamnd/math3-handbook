"""A5, Chapter 2, fig:splf-kronecker. Kronecker's chain K = K_0 in K_1 in ... in K_n.

Each step adjoins one root of what is left of f, so the step from K_{i-1} to K_i has degree at most n - i + 1, and
the whole chain has degree at most n!. The program checks the product of the bounds for small n.
"""

import math

from mhb.figlib import figure

for n in range(1, 9):
    assert math.prod(n - i + 1 for i in range(1, n + 1)) == math.factorial(n)

ALT = ("A row of boxes joined by arrows: K, K 1 equal to K of alpha 1, K 2, then dots, then K n minus 1 and K n. The "
       "arrows are marked at most n, at most n minus 1, and at the last step at most 1. Below each arrow is the root "
       "it adjoins. A brace under the row says that the degree of K n over K is at most n factorial.")

X = [0.0, 1.9, 3.8, 5.15, 6.5, 8.4]
TEXT = [r"K", r"K_1", r"K_2", r"\cdots", r"K_{n-1}", r"K_n"]
HALF = [0.32, 0.38, 0.38, 0.0, 0.5, 0.38]
UP = [r"\leq n", r"\leq n - 1", None, None, r"\leq 1"]
DOWN = [r"\alpha_1", r"\alpha_2", None, None, r"\alpha_n"]
H = 0.27


@figure("a5-splf-kronecker", size=(5.3, 1.4), alt=ALT)
def chain(c):
    for i in range(5):
        a, b = X[i] + HALF[i] + 0.08, X[i + 1] - HALF[i + 1] - 0.08
        if TEXT[i] == r"\cdots" or TEXT[i + 1] == r"\cdots":
            a, b = (a + 0.25, b) if TEXT[i] == r"\cdots" else (a, b - 0.25)
            c.arrow((a, 0), (b, 0), color="ink", width=0.6)
            continue
        c.arrow((a, 0), (b, 0), color="ink", width=0.6)
        c.label(((a + b) / 2, 0), UP[i], pos="above", size="footnotesize", color="accent", gap=4)
        c.label(((a + b) / 2, 0), DOWN[i], pos="below", size="footnotesize", gap=4)
    for x, t, w in zip(X, TEXT, HALF):
        if t == r"\cdots":
            c.label((x, 0), t, pos="center")
            continue
        c.rounded_rect(x - w, -H, x + w, H, 0.1, color="ink", width=0.6, fill="white")
        c.label((x, 0), t, pos="center")
    c.brace((X[-1] + 0.38, -0.5), (X[0] - 0.32, -0.5), label=r"[K_n : K] \leq n!", size="footnotesize")
