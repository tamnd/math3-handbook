"""T2, Chapter 4, fig:ramk-factors. The factors of x^3 - 2 modulo 5, 7 and 31 beside the primes of Z[2^(1/3)].

The program multiplies the factors out modulo p, checks that a factor of degree 2 or 3 has no root, and that the norms
p^f of the primes have the product p^3.
"""

from mhb.figlib import FULL, figure

FACTORS = {5: [(-3, 1), (4, 3, 1)], 7: [(-2, 0, 0, 1)], 31: [(-4, 1), (-7, 1), (-20, 1)]}     # low terms first
POLY = {(-3, 1): "x - 3", (4, 3, 1): "x^2 + 3x + 4", (-2, 0, 0, 1): "x^3 - 2",
        (-4, 1): "x - 4", (-7, 1): "x - 7", (-20, 1): "x - 20"}
IDEAL = {(-3, 1): r"(5, \theta - 3)", (4, 3, 1): r"(5, \theta^2 + 3\theta + 4)", (-2, 0, 0, 1): "(7)",
         (-4, 1): r"(31, \theta - 4)", (-7, 1): r"(31, \theta - 7)", (-20, 1): r"(31, \theta - 20)"}
NORM = {(5, 1): "5", (5, 2): "5^2", (7, 3): "7^3", (31, 1): "31"}
for p, hs in FACTORS.items():
    prod = [1]
    for h in hs:
        new = [0] * (len(prod) + len(h) - 1)
        for i, a in enumerate(prod):
            for j, b in enumerate(h):
                new[i + j] += a * b
        prod = new
        assert len(h) == 2 or all(sum(a * x ** k for k, a in enumerate(h)) % p for x in range(p))
    assert [a % p for a in prod] == [(-2) % p, 0, 0, 1]
    assert sum(len(h) - 1 for h in hs) == 3

ALT = ("Six rows in three groups for the primes 5, 7 and 31. Each row joins a factor of x^3 - 2 modulo p on the left "
       "to a prime ideal and its norm on the right. The norms are 5 and 25, then 343, then 31 three times.")


@figure("t2-ramk-factors", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(0, 10, -5.45, 1.2)
    for x, t in ((1.0, "p"), (3.0, r"x^3 - 2 \bmod p"), (6.6, r"\mathfrak{p}"), (9.2, r"\operatorname{N}\mathfrak{p}")):
        c.label((x, 0.85), t, pos="center", size="footnotesize")
    c.segment((0.5, 0.42), (9.7, 0.42), color="muted", width=0.5)
    y = 0.0
    for p, hs in FACTORS.items():
        n = len(hs)
        c.label((1.0, y - 0.5 * (n - 1) * 0.9), str(p), pos="center")
        for h in hs:
            c.label((3.0, y), POLY[h], pos="center", size="footnotesize")
            c.arrow((4.25, y), (5.15, y), color="accent", width=0.8)
            c.label((6.6, y), IDEAL[h], pos="center", size="footnotesize")
            c.label((9.2, y), NORM[p, len(h) - 1], pos="center", size="footnotesize")
            y -= 0.9
        if p != 31:
            c.segment((0.5, y + 0.3), (9.7, y + 0.3), color="light", width=0.5)
        y -= 0.3
