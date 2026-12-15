"""S17, Chapter 7, fig:pdiv-euclid (05-pdiv-gcd.md).

The Euclidean algorithm. (a) For 91 and 35: the remainders 21, 14, 7, 0 get smaller, and the last one that is not 0,
7, is the greatest common divisor. (b) For p(x) = x^3 - 2x^2 - 5x + 6 and s(x) = x^3 - 6x^2 + 11x - 6: the degrees
3, 3, 2 fall, the next remainder is 0, and 4x^2 - 16x + 12 = 4(x^2 - 4x + 3) gives the greatest common divisor.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

NUM = [91, 35]
while NUM[-1]:
    NUM.append(NUM[-2] % NUM[-1])
assert NUM == [91, 35, 21, 14, 7, 0]
for x in range(-5, 6):
    p = x**3 - 2 * x**2 - 5 * x + 6
    s = x**3 - 6 * x**2 + 11 * x - 6
    r = 4 * x * x - 16 * x + 12
    assert p == 1 * s + r and s == (F(x, 4) - F(1, 2)) * r

POLY = [("x^3 - 2x^2 - 5x + 6", 3), ("x^3 - 6x^2 + 11x - 6", 3), ("4x^2 - 16x + 12", 2), ("0", None)]
EQN = ["91 = 2 \\cdot 35 + 21", "35 = 1 \\cdot 21 + 14", "21 = 1 \\cdot 14 + 7", "14 = 2 \\cdot 7 + 0"]


@figure("s17-pdiv-euclid", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.5), alt="Two ladders. On the left, the numbers 91, 35, 21, 14, 7, 0 one under another, each line saying how the number above is divided by the next: 91 equals 2 times 35 plus 21, and so on; 7 is marked. On the right, the polynomials x cubed minus 2x squared minus 5x plus 6, x cubed minus 6x squared plus 11x minus 6, 4x squared minus 16x plus 12, and 0, with their degrees 3, 3, 2 written beside them; the third one is marked.")
def ladder(a, b):
    for i, n in enumerate(NUM):
        a.label((0, -i), str(n), pos="center", size="footnotesize", color="accent" if n == 7 else "ink")
        if i < 4:
            a.label((1.0, -i - 1.5), EQN[i], pos="right", size="scriptsize", color="muted")
    a.caption = "numbers"
    for i, (t, d) in enumerate(POLY):
        y = -1.25 * i
        b.label((0, y), t, pos="right", size="footnotesize", color="accent" if d == 2 else "ink")
        if d is not None:
            b.label((5.6, y), f"\\text{{degree }}{d}", pos="right", size="scriptsize", color="muted")
    b.label((0.2, -1.875), "p = 1 \\cdot s + (4x^2 - 16x + 12)", pos="right", size="scriptsize", color="muted")
    b.label((0.2, -3.125), "s = \\left(\\tfrac{x}{4} - \\tfrac{1}{2}\\right)(4x^2 - 16x + 12) + 0", pos="right", size="scriptsize", color="muted")
    b.caption = "polynomials"
