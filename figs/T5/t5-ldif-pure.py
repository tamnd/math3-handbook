"""T5, Chapter 8, fig:ldif-pure. The exponent of 3 in the discriminant of Q(cbrt m) for cube-free m.

The program does not use the rule of the text. For m not divisible by 3 it looks at the Eisenstein polynomial of a
conjugate, (x + a)^3 - m with a = m mod 3, and for m divisible by 3 at an Eisenstein polynomial of m or m^2/27.
"""

from mhb.figlib import FULL, figure


def val(i):
    k = 0
    while i % 3 == 0:
        i, k = i // 3, k + 1
    return k


def exponent(m):
    if m % 3 == 0:
        return 3 + 2 if val(m) in (1, 2) else None  # x^3 - m or x^3 - m^2/27: the terms 3 v(3) + 2
    a = 1 if m % 3 == 1 else -1
    b = a ** 3 - m  # (x + a)^3 - m = x^3 + 3a x^2 + 3 x + b
    if val(b) == 1:
        return min(3 * 1 + 0, 3 * 1 + 1, 3 + 2)
    return 1  # one unramified place and one place with e = 2, tame


POINTS = {m: exponent(m) for m in range(2, 61) if all(m % q ** 3 for q in (2, 3))}
for m, v in POINTS.items():
    assert v == (5 if m % 3 == 0 else (1 if m % 9 in (1, 8) else 3))

ALT = ("Points over the numbers m from 2 to 60. The heights are 5 at the multiples of 3, 1 at the numbers that are 1 or "
       "8 modulo 9, and 3 at the others. There is no point at the multiples of 8 and of 27.")


@figure("t5-ldif-pure", size=(FULL, 1.95), aspect="auto", alt=ALT)
def plot(c):
    c.view(-4.2, 64.5, -1.5, 6.2)
    for y in (1, 3, 5):
        c.segment((0, y), (61, y), color="light", width=0.5)
        c.label((-0.8, y), str(y), pos="left", size="scriptsize", color="muted", gap=0)
    for m in range(0, 61, 9):
        c.segment((m, 0), (m, 5.6), color="muted", width=0.5, dash="dashed")
        c.label((m, -0.8), str(m), pos="center", size="scriptsize", color="muted", gap=0)
    c.arrow((0, 0), (62.6, 0), color="ink", width=0.7)
    c.label((63.2, -0.8), "m", pos="center", size="footnotesize", gap=0)
    for m, v in POINTS.items():
        c.point((m, v), color="accent" if v == 5 else "ink", hollow=v == 1)
