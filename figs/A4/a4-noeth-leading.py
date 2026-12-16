"""A4, Chapter 11, fig:noeth-leading. The ideals L_d(I) of leading coefficients for I = (4, 2x + 2, x^2 + 3) in Z[x].

For each d the program takes a polynomial of I of degree d with the least positive leading coefficient: 4, 2x + 2,
x^2 + 3, and x^(d-2) (x^2 + 3) after that. It checks the two facts of the text that show these are least: the
homomorphism Z[x] -> Z/4 with x -> 1 kills the generators, so every constant of I is a multiple of 4; and modulo 2
the ideal becomes ((x + 1)^2), which has no polynomial of degree 1, so L_1 contains no odd number. So L_0 = (4),
L_1 = (2) and L_d = (1) for d >= 2. Row d marks the multiples of the generator of L_d among -8, ..., 8.
"""

from mhb.figlib import FULL, figure

GENS = [[4], [2, 2], [3, 0, 1]]                       # coefficient lists, constant term first


def ev(f, x, m):
    return sum(c * x ** i for i, c in enumerate(f)) % m


def mul(f, g, m):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] = (out[i + j] + a * b) % m
    return out


assert all(ev(f, 1, 4) == 0 for f in GENS)                       # Z[x] -> Z/4, x -> 1, kills I
assert [c % 2 for c in GENS[0]] == [0] and [c % 2 for c in GENS[1]] == [0, 0]
assert [c % 2 for c in GENS[2]] == mul([1, 1], [1, 1], 2)       # x^2 + 3 = (x + 1)^2 modulo 2

POLYS = ["4", "2x + 2", "x^2 + 3", "x^3 + 3x", "x^4 + 3x^2"]
LEAD = [4, 2, 1, 1, 1]
SHIFTED = [[4], [2, 2], [3, 0, 1], [0, 3, 0, 1], [0, 0, 3, 0, 1]]
for d, f in enumerate(SHIFTED):
    assert len(f) == d + 1 and f[-1] == LEAD[d]
    assert d < 3 or f == [0] * (d - 2) + GENS[2]                  # x^(d-2) (x^2 + 3) lies in I
assert all(LEAD[d] % LEAD[d + 1] == 0 for d in range(4))         # L_0 in L_1 in ...
N = 8

ALT = ("Five rows of the integers -8 to 8, for d = 0 to 4 from bottom to top. Row 0, L_0 = (4), marks the multiples "
       "of 4; row 1, L_1 = (2), marks the even numbers; rows 2, 3 and 4, L_d = (1), mark every integer. On the right "
       "of each row is a polynomial of I of degree d with that leading coefficient: 4, 2x + 2, x^2 + 3, x^3 + 3x, "
       "x^4 + 3x^2.")


@figure("a4-noeth-leading", size=(FULL, 2.3), aspect="auto", alt=ALT)
def leading(c):
    for d, g in enumerate(LEAD):
        y = 0.9 * d
        c.number_line(-N, N, 1, y=y, labels=False, arrows="<->", over=0.4)
        for x in range(-N, N + 1):
            if x % g == 0:
                c.point((x, y), color="accent", r=1.9)
        c.label((-N - 0.9, y), f"L_{d} = ({g})", pos="left", size="footnotesize")
        c.label((N + 0.9, y), POLYS[d], pos="right", size="footnotesize", color="muted")
    for x in (-8, -4, 0, 4, 8):
        c.label((x, 0), str(x), pos="below", size="scriptsize", gap=3)
