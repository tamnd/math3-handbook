"""T2, Chapter 4, fig:ramk-tower. The tower K, L^D, L^I, L with e and f of each step, and the case p = 2 for x^3 - 2.

For the splitting field of x^3 - 2 the program checks g = 1, f = 2, e = 3 for p = 2: x^2 + x + 1 has no root modulo 2,
so f is even, x^3 - 2 is Eisenstein, so 3 divides e, and efg = 6. The degrees of the steps multiply to the degree of L.
"""

from mhb.figlib import FULL, figure

assert all((x * x + x + 1) % 2 for x in (0, 1)) and -2 % 2 == 0 and -2 % 4 != 0
E, FF, G = 3, 2, 1
assert (E % 3, FF % 2) == (0, 0) and E * FF * G == 6
STEPS = [("g", 1, 1), ("f", 1, "f"), ("e", "e", 1)]                       # degree, e and f of each step
STEPS2 = [(G, 1, 1), (FF, 1, FF), (E, E, 1)]
assert all(d == e * f or d == 1 for d, e, f in STEPS2) and G * FF * E == 6

FIELDS = ["K", "L^D", "L^I", "L"]
PRIMES = [r"\mathfrak{p}", r"\mathfrak{P}_D", r"\mathfrak{P}_I", r"\mathfrak{P}"]
FIELDS2 = [r"\mathbb{Q} = L^D", r"L^I = \mathbb{Q}(\omega)", r"L = \mathbb{Q}(\sqrt[3]{2}, \omega)"]

ALT = ("Two towers of fields. Left, K, L^D, L^I and L from below, with the degrees g, f and e of the steps; e and f are 1 "
       "and 1, then 1 and f, then e and 1. Right, Q = L^D, L^I = Q(omega) and L = Q(cube root of 2, omega), with the "
       "degrees 2 and 3; e and f are 1 and 2, then 3 and 1.")


@figure("t2-ramk-tower", size=(FULL, 2.8), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.0, 10.6, -0.35, 3.75)
    c.label((0.3, 3.5), r"\text{degree}", pos="center", size="scriptsize")
    c.label((2.9, 3.5), "e,\\ f", pos="center", size="scriptsize")
    c.label((6.8, 3.0), r"\text{degree}", pos="center", size="scriptsize")
    c.label((9.8, 3.0), "e,\\ f", pos="center", size="scriptsize")
    for k, (name, prime) in enumerate(zip(FIELDS, PRIMES)):
        c.label((0.9, k), name, pos="center")
        c.label((2.0, k), prime, pos="center", color="accent")
    for k, (d, e, f) in enumerate(STEPS):
        c.segment((0.9, k + 0.22), (0.9, k + 0.78), width=0.8)
        c.segment((2.0, k + 0.24), (2.0, k + 0.76), width=0.8, color="accent")
        c.label((0.3, k + 0.5), d, pos="center", size="footnotesize")
        c.label((2.9, k + 0.5), rf"{e},\ {f}", pos="center", size="footnotesize")
    c.segment((4.35, -0.2), (4.35, 3.6), color="light", width=0.6)
    ys = [0.5, 1.5, 2.5]
    for y, name, prime in zip(ys, FIELDS2, ("2", r"\mathfrak{P}_I", r"\mathfrak{P}")):
        c.label((7.4, y), name, pos="center", size="footnotesize")
        c.label((9.1, y), prime, pos="center", color="accent")
    for y, (d, e, f) in zip(ys, STEPS2[1:]):
        c.segment((7.4, y + 0.22), (7.4, y + 0.78), width=0.8)
        c.segment((9.1, y + 0.24), (9.1, y + 0.76), width=0.8, color="accent")
        c.label((6.8, y + 0.5), str(d), pos="center", size="footnotesize")
        c.label((9.8, y + 0.5), rf"{e},\ {f}", pos="center", size="footnotesize")
