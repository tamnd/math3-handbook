"""T8, Chapter 4, fig:dlwt-reduction. The two products of the reduction for A = 1 - sqrt2 [sqrt2].

A coefficient a + b sqrt2 is stored as (a, b) and an exponent m sqrt2 as m. The program computes B and C and checks them.
"""

from collections import defaultdict

from mhb.figlib import figure


def product(u, v):
    out = defaultdict(lambda: (0, 0))
    for m, (a, b) in u.items():
        for n, (c, d) in v.items():
            x, y = out[m + n]
            out[m + n] = (x + a * c + 2 * b * d, y + a * d + b * c)
    return {m: x for m, x in out.items() if x != (0, 0)}


A = {0: (1, 0), 1: (0, -1)}
A2 = {m: (a, -b) for m, (a, b) in A.items()}
B = product(A, A2)
B2 = {-m: x for m, x in B.items()}
C = product(B, B2)
assert B == {0: (1, 0), 2: (-2, 0)} and C == {0: (5, 0), 2: (-2, 0), -2: (-2, 0)}

ALT = ("Three boxes from top to bottom: A = 1 - sqrt 2 [sqrt 2], B = 1 - 2 [2 sqrt 2], C = 5 - 2 [2 sqrt 2] - 2 [-2 "
       "sqrt 2]. The arrow from A to B has the factor 1 + sqrt 2 [sqrt 2] and the text conjugate coefficients, the "
       "arrow from B to C has the factor 1 - 2 [-2 sqrt 2] and the text conjugate exponents. Texts at the right of "
       "the boxes: coefficients in Q(sqrt 2); coefficients in Q; C is complete.")

ROWS = [(r"A = 1 - \sqrt2\,[\sqrt2]", r"coefficients in $\mathbb{Q}(\sqrt2)$"),
        (r"B = 1 - 2\,[2\sqrt2]", r"coefficients in $\mathbb{Q}$"),
        (r"C = 5 - 2\,[2\sqrt2] - 2\,[-2\sqrt2]", r"$C$ is complete")]
STEPS = [(r"\times\;(1 + \sqrt2\,[\sqrt2])", "conjugate coefficients"), (r"\times\;(1 - 2\,[-2\sqrt2])", "conjugate exponents")]


@figure("t8-dlwt-reduction", size=(5.1, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.75, 3.6, -4.5, 0.5)
    for k, (t, words) in enumerate(ROWS):
        y = -2.0 * k
        c.region([(-1.7, y - 0.45), (1.7, y - 0.45), (1.7, y + 0.45), (-1.7, y + 0.45)], color="accent", edge="accent")
        c.label((0, y), t, pos="center")
        c.text((1.95, y), words, pos="right", size="footnotesize")
    for k, (t, words) in enumerate(STEPS):
        y = -2.0 * k
        c.arrow((0, y - 0.45), (0, y - 1.55), color="ink")
        c.label((-0.1, y - 1), t, pos="left", size="footnotesize")
        c.text((0.1, y - 1), words, pos="right", size="footnotesize", color="muted")
