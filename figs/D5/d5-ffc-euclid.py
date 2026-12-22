"""D5, Chapter 5, fig:ffc-euclid. The degrees of t_i and r_(i-1) in the run of ex:ffc-euclid.

The polynomials over F_2 are bit strings, a = x^8 + x^4 + x^3 + x + 1 and b = x^6 + x^4 + x + 1. The program runs Euclid's
algorithm, checks r_i = t_i b modulo a, the inverse CA of the byte 53, and that the two degrees add up to 8 in each row.
"""

from mhb.figlib import figure, tint

A, B = 0b100011011, 0x53


def mul(a, b):
    r = 0
    while b:
        r ^= a if b & 1 else 0
        a, b = a << 1, b >> 1
    return r


def divmod2(a, b):
    q = 0
    while a.bit_length() >= b.bit_length():
        e = a.bit_length() - b.bit_length()
        a, q = a ^ b << e, q | 1 << e
    return q, a


R, T = [A, B], [0, 1]
while R[-1]:
    q, r = divmod2(R[-2], R[-1])
    T.append(T[-2] ^ mul(q, T[-1]))
    R.append(r)
assert all(divmod2(mul(t, B) ^ r, A)[1] == 0 for r, t in zip(R, T)) and T[4] == 0xCA and R[4] == 1
ROWS = [(i, T[i].bit_length() - 1, R[i - 1].bit_length() - 1) for i in range(1, len(R))]
assert ROWS == [(1, 0, 8), (2, 2, 6), (3, 6, 2), (4, 7, 1), (5, 8, 0)]

ALT = ("Five horizontal bars of length 8, for the rows 1 to 5. Each is split into the degree of t i on the left and the "
       "degree of r i minus 1 on the right. The splits are 0 and 8, 2 and 6, 6 and 2, 7 and 1, 8 and 0.")


@figure("d5-ffc-euclid", size=(4.6, 2.2), alt=ALT)
def degrees(c):
    h = 0.62
    for i, t, r in ROWS:
        y = -i
        if t:
            c.polygon([(0, y), (t, y), (t, y + h), (0, y + h)], color="ink", width=0.6, fill=tint("accent", 0.45))
            c.label((t / 2, y + h / 2), str(t), pos="center", size="footnotesize", gap=0)
        if r:
            c.polygon([(t, y), (8, y), (8, y + h), (t, y + h)], color="ink", width=0.6, fill="light")
            c.label((t + r / 2, y + h / 2), str(r), pos="center", size="footnotesize", gap=0)
        c.label((-0.15, y + h / 2), f"i = {i}", pos="left", size="footnotesize")
    c.label((0, 0.05), r"\deg t_i", pos="right", size="footnotesize", color="accent", gap=0)
    c.label((8, 0.05), r"\deg r_{i-1}", pos="left", size="footnotesize", gap=0)
    for x in range(9):
        c.label((x, -5.12), str(x), pos="below", size="scriptsize", color="muted")
