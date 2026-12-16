"""A4, Chapter 5, fig:pring-mod-p. A product read modulo a prime that divides all its coefficients.

The product (4x + 6)(3x + 3) = 12x^2 + 30x + 18 has content 6. Modulo 2 the first factor becomes 0, and modulo 3 the
second factor becomes 0, as the proof of Gauss's lemma predicts: (R/(p))[x] is a domain, so a zero product has a
zero factor. The program multiplies, reduces modulo 2 and 3, and checks which factor vanishes.
"""

from mhb.figlib import FULL, figure, tint

F = [4, 6]
G = [3, 3]
FG = [F[0] * G[0], F[0] * G[1] + F[1] * G[0], F[1] * G[1]]
assert FG == [12, 30, 18]
RED = {p: ([a % p for a in F], [a % p for a in G], [a % p for a in FG]) for p in (2, 3)}
assert RED[2] == ([0, 0], [1, 1], [0, 0, 0]) and RED[3] == ([1, 0], [0, 0], [0, 0, 0])

NAMES = ["4x + 6", "3x + 3", "12x^2 + 30x + 18"]
ALT = ("Two panels of three rows each, for 4x + 6, 3x + 3 and their product 12x^2 + 30x + 18. Each row shows the "
       "coefficients reduced modulo a prime, leading coefficient first. Left, modulo 2: 0 0, 1 1 and 0 0 0. Right, "
       "modulo 3: 1 0, 0 0 and 0 0 0. Nonzero cells are shaded, so in each panel one factor and the product are "
       "blank.")

S = 0.5


def panel(c, p):
    c.label((0.95, 0.5), rf"p = {p}", pos="above", size="footnotesize")
    for r, (name, coeffs) in enumerate(zip(NAMES, RED[p])):
        y = -r * 0.75
        c.label((-0.1, y + S / 2), name, pos="left", size="footnotesize")
        for i, v in enumerate(coeffs):
            x = 0.2 + i * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4,
                   fill=tint("accent", 0.35) if v else None)
            c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize", gap=0)


@figure("a4-pring-mod-p", size=(FULL, 1.6), panels=2, alt=ALT)
def mod_p(left, right):
    panel(left, 2)
    panel(right, 3)
