"""A8, Chapter 11, fig:modr-lift. The roots of x^7 - 1 in F_8 matched with the seventh roots of unity.

The program computes the powers of the class of x in F_8 = F_2[x]/(x^3 + x + 1) as bit vectors (the coefficients of
1, x, x^2), checks that they are 7 distinct nonzero elements with x^7 = 1, and checks that x^3 + x + 1 divides
Phi_7 modulo 2, with the other factor x^3 + x^2 + 1.
"""

import cmath

from mhb.figlib import FULL, figure


def times_x(v):
    # v = (a0, a1, a2) is a0 + a1 x + a2 x^2; x^3 = x + 1
    a0, a1, a2 = v
    return (a2, (a0 + a2) % 2, a1)


POW = [(1, 0, 0)]
for _ in range(7):
    POW.append(times_x(POW[-1]))
assert POW[7] == (1, 0, 0) and len(set(POW[:7])) == 7 and (0, 0, 0) not in POW


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % 2
    return out


assert pmul([1, 1, 0, 1], [1, 0, 1, 1]) == [1] * 7     # (1 + x + x^3)(1 + x^2 + x^3) = Phi_7 mod 2

ALT = ("Left, a circle with seven dots, the seventh roots of unity zeta to the j for j = 0 to 6. Right, a column of "
       "seven bit vectors, the powers of x bar in F_8: 100, 010, 001, 110, 011, 111, 101, read as the coefficients "
       "of 1, x, x squared. Thin lines join x bar to the j with zeta to the j.")


@figure("a8-modr-lift", size=(FULL, 2.4), alt=ALT)
def lift(c):
    c.view(-2.6, 10.8, -2.6, 2.6)
    c.circle((0, 0), 1.9, color="muted", width=0.5)
    for j in range(7):
        z = cmath.exp(2j * cmath.pi * j / 7)
        p = (1.9 * z.real, 1.9 * z.imag)
        c.point(p, color="series1", r=2.0)
        c.label(p, f"\\zeta^{j}" if j > 1 else ("1" if j == 0 else "\\zeta"), pos=(cmath.phase(z) * 180 / cmath.pi),
                size="scriptsize", color="series1")
        y = 2.1 - 0.7 * j
        bits = "".join(str(b) for b in POW[j])
        c.text((8.0, y), bits, pos="center", size="footnotesize")
        c.label((9.6, y), f"\\bar x^{j}", pos="center", size="scriptsize", color="series2")
        c.segment((p[0] + 0.25 * z.real, p[1] + 0.25 * z.imag), (7.3, y), color="light", width=0.4)
    c.text((8.0, 2.55), r"$\mathbb{F}_8$", size="footnotesize")
