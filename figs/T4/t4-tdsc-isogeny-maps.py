"""T4, Chapter 5, fig:tdsc-isogeny-maps.

Descent by 2-isogeny on E : y^2 = x^3 + 3x (a = 0, b = 3) and its partner Ebar : y^2 = x^3 - 12x. Top row: the
candidates 1, 3, -1, -3 for alpha; the classes 1 = alpha(O) and 3 = alpha(T) are hit, and -1, -3 fail the real
test. Bottom row: the eight candidates for alphabar, the squarefree divisors of -12; the classes 1, -3 = alphabar(Tbar),
-2 = alphabar(-2, 4) and their product 6 are hit, and 2, -1, 3, -6 fail the test at 3. So 2^r = 2 * 4 / 4 and r = 1.

The method: the program checks the points on the curves and the group of hit classes. For a failing d it checks that
the quartic N^2 = d M^4 + (b/d) e^4 has no solution modulo 9 with M and e not both divisible by 3 (for the test at 3),
or that both coefficients are negative (for the real test).
"""

from mhb.figlib import FULL, figure


def sqf(m):
    s, m, d, k = (-1 if m < 0 else 1), abs(m), 1, 2
    while k * k <= m:
        while m % (k * k) == 0:
            m //= k * k
        if m % k == 0:
            d, m = d * k, m // k
        k += 1
    return s * d * m


def real_fails(d, b):
    return d < 0 and b // d < 0


def three_fails(d, b):
    for M in range(9):
        for e in range(9):
            if M % 3 == 0 and e % 3 == 0:
                continue
            r = (d * M ** 4 + (b // d) * e ** 4) % 9
            if any(N * N % 9 == r for N in range(9)):
                return False
    return True


B, BBAR = 3, -12
assert 1 ** 3 + 3 * 1 == 2 ** 2 and (-2) ** 3 - 12 * (-2) == 4 ** 2
ALPHA = [1, 3, -1, -3]
ABAR = [1, -2, -3, 6, 2, -1, 3, -6]
HIT = {1, sqf(B)}
HITBAR = {1, sqf(BBAR), sqf(-2), sqf(sqf(BBAR) * sqf(-2))}
assert HIT == {1, 3} and HITBAR == {1, -2, -3, 6}
assert sorted(ABAR) == sorted(s * d for s in (1, -1) for d in (1, 2, 3, 6) if 12 % d == 0)
MARK = {d: ("R" if real_fails(d, B) else "3") for d in ALPHA if d not in HIT}
MARKBAR = {d: ("R" if real_fails(d, BBAR) else "3") for d in ABAR if d not in HITBAR}
assert MARK == {-1: "R", -3: "R"} and MARKBAR == {2: "3", -1: "3", 3: "3", -6: "3"}
assert all(three_fails(d, BBAR) for d in MARKBAR) and not any(three_fails(d, BBAR) for d in HITBAR)
assert 2 ** 1 == len(HIT) * len(HITBAR) // 4

ALT = ("Two rows of boxes. Top row, labelled alpha on E: y^2 = x^3 + 3x, has boxes 1, 3, -1, -3; the boxes 1 and 3 "
       "are filled and -1, -3 carry the mark R. Bottom row, labelled alpha-bar on Ebar: y^2 = x^3 - 12x, has boxes "
       "1, -2, -3, 6, 2, -1, 3, -6; the first four are filled and the last four carry the mark 3.")


def row(c, y, classes, hit, mark):
    for i, d in enumerate(classes):
        box = [(i, y), (i + 0.85, y), (i + 0.85, y + 0.85), (i, y + 0.85)]
        if d in hit:
            c.region(box, color="accent", k=0.6)
        c.polygon(box, color="muted", width=0.5)
        c.label((i + 0.425, y + 0.425), str(d), pos="center")
        if d in mark:
            c.text((i + 0.425, y), mark[d], pos="below", size="footnotesize", color="muted")


@figure("t4-tdsc-isogeny-maps", size=(FULL, 1.9), aspect="equal", alt=ALT)
def isogeny_maps(c):
    c.view(-4.2, 8.1, -0.55, 3.2)
    c.text((-0.3, 2.42), r"$\alpha$ on $y^2 = x^3 + 3x$", pos="left")
    row(c, 2.0, ALPHA, HIT, MARK)
    c.text((-0.3, 0.42), r"$\bar{\alpha}$ on $y^2 = x^3 - 12x$", pos="left")
    row(c, 0.0, ABAR, HITBAR, MARKBAR)
