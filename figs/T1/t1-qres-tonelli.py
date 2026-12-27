"""T1, Chapter 3, fig:qres-tonelli. The Tonelli-Shanks method for x^2 = 5 (mod 41).

Here 41 - 1 = 2^3 * 5, the least nonresidue is 3, and c = 3^5 = 38 has order 8. The method starts with x = 5^3 = 2
and the error t = 5^5 = 9, with x^2 = 5t. Each round multiplies x by a power b of c and t by b^2, and the order of t
falls from 4 to 2 to 1. The program runs the method, records the rows of the table, and checks that 28^2 = 5.
"""

from mhb.figlib import FULL, figure, tint

P, A, Z = 41, 5, 3


def order(t):
    k = 1
    while t != 1:
        t, k = t * t % P, 2 * k
    return k


q, m = P - 1, 0
while q % 2 == 0:
    q, m = q // 2, m + 1
c, t, x = pow(Z, q, P), pow(A, q, P), pow(A, (q + 1) // 2, P)
ROWS = [(x, t, order(t), c, "")]
while t != 1:
    i = order(t).bit_length() - 1
    b = c
    for _ in range(m - i - 1):
        b = b * b % P
    x, c = x * b % P, b * b % P
    t, m = t * c % P, i
    ROWS.append((x, t, order(t), c, str(b)))
    assert x * x % P == A * t % P
assert [r[:3] for r in ROWS] == [(2, 9, 4), (35, 40, 2), (28, 1, 1)] and 28 * 28 % P == A

ALT = ("A table with three rows, the start and two rounds, and columns b, x, t, the order of t, and c. Start: x is "
       "2, t is 9 of order 4, c is 38. Round 1: b is 38, x is 35, t is 40 of order 2, c is 9. Round 2: b is 9, x is "
       "28, t is 1 of order 1. The answer 28 is framed, and beside it stands that its square is 5 modulo 41.")


@figure("t1-qres-tonelli", size=(FULL, 1.5), alt=ALT)
def table(c_):
    heads = [r"$b$", r"$x$", r"$t$", r"order of $t$", r"$c$"]
    w, h = 1.05, 0.3
    names = ["start", "round 1", "round 2"]
    for j, s in enumerate(heads):
        c_.text((1.3 + j * w, 0.35), s, pos="center", size="footnotesize")
    for i, (x, t, o, cc, b) in enumerate(ROWS):
        y = -i * h
        c_.text((0.3, y), names[i], pos="center", size="footnotesize", color="muted")
        for j, v in enumerate((b if b else "-", x, t, o, cc)):
            fill = tint("series2", 0.85) if (j == 1 and i == len(ROWS) - 1) else None
            if fill:
                c_.rounded_rect(1.3 + j * w - 0.3, y - 0.12, 1.3 + j * w + 0.3, y + 0.12, 0.03,
                                color="series2", width=0.4, fill=fill)
            c_.label((1.3 + j * w, y), str(v), pos="center", size="footnotesize")
    c_.text((1.3 + 5 * w - 0.2, -2 * h), r"$28^2 \equiv 5 \pmod{41}$", pos="right", size="footnotesize")
