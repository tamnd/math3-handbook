"""T4, Chapter 5, fig:tdsc-grid.

The 64 candidates (d1, d2) of y^2 = x^3 - 36x, with roots e = (0, 6, -6), d1 across and d2 down, each in
{1, 2, 3, 6, -1, -2, -3, -6}. A cell is marked R when d1 d2 < 0, so the covering has no real point. It is marked 2
when the covering has no point over Q_2. The eight filled cells are delta of a rational point, labelled by its
x-coordinate: 25/4 (for 2P, the class of O), 0, 6 and -6 (the points of order 2), and -3, 12, -2 and 18.

The method: the program computes delta of the eight points with exact arithmetic and checks that the images form a
group of order 8. For the test at 2 it checks that the two equations of the covering have no solution modulo 16
with u, v, w, t not all even; a point over Q_2, scaled to coprime 2-adic integers, would give one. It also checks
that every filled cell has such a solution, and that every cell with d1 d2 > 0 is filled or marked 2.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

E = (0, 6, -6)
D = [1, 2, 3, 6, -1, -2, -3, -6]


def sqf(q):
    q = Fr(q)
    m = q.numerator * q.denominator
    s, m, d, k = (-1 if m < 0 else 1), abs(m), 1, 2
    while k * k <= m:
        while m % (k * k) == 0:
            m //= k * k
        if m % k == 0:
            d, m = d * k, m // k
        k += 1
    return s * d * m


def delta(x):
    x = Fr(x)
    if x == E[0]:
        return (sqf((E[0] - E[1]) * (E[0] - E[2])), sqf(x - E[1]))
    if x == E[1]:
        return (sqf(x - E[0]), sqf((E[1] - E[0]) * (E[1] - E[2])))
    return (sqf(x - E[0]), sqf(x - E[1]))


def is_square(q):
    q = Fr(q)
    if q < 0:
        return False
    a, b = q.numerator, q.denominator
    ra, rb = int(a ** 0.5 + 0.5), int(b ** 0.5 + 0.5)
    return ra * ra == a and rb * rb == b


XS = {Fr(25, 4): "25/4", Fr(0): "0", Fr(6): "6", Fr(-6): "-6", Fr(-3): "-3", Fr(12): "12", Fr(-2): "-2",
      Fr(18): "18"}
assert all(is_square(x ** 3 - 36 * x) for x in XS)
HIT = {delta(x): lab for x, lab in XS.items()}
assert len(HIT) == 8
assert all((sqf(a[0] * b[0]), sqf(a[1] * b[1])) in HIT for a in HIT for b in HIT)
assert HIT[(1, 1)] == "25/4" and HIT[(2, 3)] == "18" and HIT[(-2, -2)] == "-2" and HIT[(3, 6)] == "12"


def local_two(d1, d2, m=16):
    for u in range(m):
        for t in range(m):
            for v in range(m):
                if (d1 * u * u - d2 * v * v - (E[1] - E[0]) * t * t) % m:
                    continue
                for w in range(m):
                    if (u | v | w | t) % 2 and (d1 * u * u - d1 * d2 * w * w - (E[2] - E[0]) * t * t) % m == 0:
                        return True
    return False


MARK = {}
for d1 in D:
    for d2 in D:
        if (d1, d2) in HIT:
            assert local_two(d1, d2)
            MARK[(d1, d2)] = HIT[(d1, d2)]
        elif d1 * d2 < 0:
            MARK[(d1, d2)] = "R"
        else:
            assert not local_two(d1, d2)
            MARK[(d1, d2)] = "2"
assert sum(v == "R" for v in MARK.values()) == 32 and sum(v == "2" for v in MARK.values()) == 24

ALT = ("An 8 by 8 grid. Columns are d1 = 1, 2, 3, 6, -1, -2, -3, -6 and rows are d2 in the same order. The cells "
       "where d1 and d2 have opposite signs, the top right and bottom left quarters, are marked R. In the other two "
       "quarters eight cells are filled: (1, 1) labelled 25/4, (6, 2) labelled 6, (2, 3) labelled 18, (3, 6) "
       "labelled 12, (-1, -6) labelled 0, (-6, -3) labelled -6, (-3, -1) labelled -3 and (-2, -2) labelled -2. The "
       "remaining 24 cells are marked 2.")


@figure("t4-tdsc-grid", size=(4.5, 3.4), aspect="equal", alt=ALT)
def grid(c):
    c.view(-1.3, 8.2, -0.25, 9.0)
    for i, d1 in enumerate(D):
        c.label((i + 0.5, 8), str(d1), pos="above", size="footnotesize")
        for j, d2 in enumerate(D):
            x0, y0 = i, 7 - j
            box = [(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)]
            m = MARK[(d1, d2)]
            if m not in ("R", "2"):
                c.region(box, color="accent", k=0.6)
                c.label((x0 + 0.5, y0 + 0.5), m, pos="center", size="footnotesize")
            else:
                c.text((x0 + 0.5, y0 + 0.5), m, pos="center", size="footnotesize", color="muted")
            c.polygon(box, color="light", width=0.4)
    for j, d2 in enumerate(D):
        c.label((0, 7.5 - j), str(d2), pos="left", size="footnotesize")
    c.label((4, 8.45), "d_1", pos="above", size="footnotesize")
    c.label((-0.6, 4), "d_2", pos="left", size="footnotesize")
    c.segment((4, 0), (4, 8), color="muted", width=0.8)
    c.segment((0, 4), (8, 4), color="muted", width=0.8)
