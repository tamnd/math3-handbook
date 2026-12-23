"""T5, Chapter 5, fig:lext-several. The irreducible factors of x^3 - 10 over Q_p for p = 2, 3, 5, 7, 11.

For p = 7 and 11 the factors come from the number of roots modulo p. For p = 2 and 5 the polynomial is Eisenstein.
For p = 3 there is a root modulo 3^8, and only one class modulo 3^7 contains such roots. The quadratic factor gives
Q_3(zeta), which has e = 2.
"""

from mhb.figlib import FULL, figure, tint


def roots(m):
    return [x for x in range(m) if (x ** 3 - 10) % m == 0]


PLACES = {}
for p in (2, 3, 5, 7, 11):
    if 10 % p == 0:
        assert 10 % (p * p) != 0
        PLACES[p] = [(3, 1)]
    elif p == 3:
        assert len({x % 3 ** 7 for x in roots(3 ** 8)}) == 1
        PLACES[p] = [(1, 1), (2, 1)]
    else:
        PLACES[p] = {0: [(1, 3)], 1: [(1, 1), (1, 2)], 3: [(1, 1)] * 3}[len(roots(p))]
assert all(sum(e * f for e, f in row) == 3 for row in PLACES.values())
assert PLACES[7] == [(1, 3)] and PLACES[11] == [(1, 1), (1, 2)]

ALT = "Five rows of boxes with the total width 3. " + " ".join(
    f"For p = {p} the boxes are " + " and ".join(f"e = {e}, f = {f}" for e, f in row) + "." for p, row in PLACES.items())


@figure("t5-lext-several", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.7, 9.9, -5.0, 0.8)
    w, g = 3.0, 0.1
    for k in range(4):
        c.label((w * k, 0.3), str(k), pos="above", size="scriptsize", color="muted")
        c.segment((w * k, 0.3), (w * k, -4.9), color="light", width=0.5)
    for r, (p, row) in enumerate(PLACES.items()):
        x = 0
        c.label((-0.35, -r - 0.4), f"p = {p}", pos="left", size="footnotesize")
        for e, f in row:
            c.rounded_rect(w * x + g, -r - 0.76, w * (x + e * f) - g, -r - 0.04, 0.12, color="accent", width=0.9,
                           fill=tint("accent", 0.55 if e > 1 else 0.88))
            c.label((w * (x + e * f / 2), -r - 0.4), rf"e = {e}, \; f = {f}", pos="center", size="footnotesize")
            x += e * f
