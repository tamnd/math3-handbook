"""A7, Chapter 10, fig:dede-class-group. All ideals of Z[sqrt(-5)] of norm at most 10, sorted by their class.

An ideal of norm n is a sublattice with the basis (a, 0), (b, c), 0 <= b < a, ac = n, closed under sqrt(-5). The program
lists all of them, and calls an ideal principal when it contains an element whose norm is its index. It finds eight
principal ideals and seven others, and names each: P has a = b mod 2, Q a = b mod 3, Q' a = -b mod 3, S a = -3b mod 7
and S' a = 3b mod 7.
"""

import math

from mhb.figlib import WIDE, figure


def inside(h, u):
    a, b, c = h
    return u[1] % c == 0 and (u[0] - u[1] // c * b) % a == 0


def is_ideal(h):
    a, b, c = h
    return inside(h, (0, a)) and inside(h, (-5 * c, b))


def generator(h):
    n = h[0] * h[2]
    m = math.isqrt(n)
    return next(((x, y) for x in range(m + 1) for y in range(-m, m + 1)
                 if x * x + 5 * y * y == n and (x > 0 or y > 0) and inside(h, (x, y))), None)


ALL = [(a, b, n // a) for n in range(1, 11) for a in range(1, n + 1) if n % a == 0 for b in range(a) if is_ideal((a, b, n // a))]
PRINCIPAL = {h: generator(h) for h in ALL if generator(h)}
OTHER = [h for h in ALL if h not in PRINCIPAL]
assert len(PRINCIPAL) == 8 and len(OTHER) == 7
assert sorted(PRINCIPAL.values()) == [(0, 1), (1, -1), (1, 0), (1, 1), (2, -1), (2, 0), (2, 1), (3, 0)]
NAMES = {(2, 1, 1): "P", (3, 1, 1): "Q", (3, 2, 1): "Q'", (7, 4, 1): "S", (7, 3, 1): "S'", (4, 2, 2): "2P",
         (10, 5, 1): r"\sqrt{-5}\,P"}
assert set(NAMES) == set(OTHER)
assert all(inside((4, 2, 2), u) for u in ((4, 0), (2, 2))) and all(inside((10, 5, 1), u) for u in ((0, 2), (-5, 1)))
assert all(inside((7, 4, 1), u) for u in ((7, 0), (-3, 1))) and all(inside((7, 3, 1), u) for u in ((7, 0), (3, 1)))

ALT = ("Two columns of ideals over a vertical axis of norms from 1 to 10. Left, principal ideals: (1), (2) at 4, "
       "(sqrt(-5)) at 5, (1 + sqrt(-5)) and (1 - sqrt(-5)) at 6, (3), (2 + sqrt(-5)) and (2 - sqrt(-5)) at 9. Right, the "
       "class of P: P at 2, Q and Q' at 3, S and S' at 7, 2P at 8, sqrt(-5) P at 10. A dashed line runs above norm 2.")

COL = "accent"
H = 0.36


def tex(u):
    x, y = u
    root = "" if y == 0 else ("+" if y > 0 else "-") + r"\sqrt{-5}"
    return "(" + ((str(x) if x else "") + root).lstrip("+") + ")"


@figure("a7-dede-class-group", size=(WIDE * 1.12, 2.9), alt=ALT)
def class_group(c):
    c.arrow((0, 0.6 * H), (0, 10.8 * H), color="muted", width=0.5)
    c.text((0, 10.9 * H), "norm", pos="above", size="footnotesize", color="muted")
    for n in range(1, 11):
        c.label((0, n * H), str(n), pos="left", size="scriptsize", color="muted")
        c.segment((-0.04, n * H), (0.04, n * H), color="muted", width=0.5)
    c.segment((-0.1, 2.5 * H), (7.2, 2.5 * H), color="muted", width=0.7, dash="dashed")
    c.segment((4.15, 0.6 * H), (4.15, 10.8 * H), color="muted", width=0.4)
    c.text((2.1, 10.9 * H), "principal", pos="above", size="footnotesize")
    c.label((5.7, 10.9 * H), r"\text{class of } P", pos="above", size="footnotesize")
    for x0, step, names in ((0.45, 1.25, {h: tex(g) for h, g in PRINCIPAL.items()}), (4.6, 1.2, NAMES)):
        rows = {}
        for h in sorted(names, key=lambda h: (h[0] * h[2], len(names[h]), "-\\" in names[h])):
            n = h[0] * h[2]
            k = rows.get(n, 0)
            rows[n] = k + 1
            c.point((x0 + k * step, n * H), names[h], pos="right", color=COL, r=1.9, size="footnotesize")
