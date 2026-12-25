"""A7, Chapter 8, fig:acmp-newton. Newton's method for x^2 + 1 from the root 2 modulo 5, in base 5.

Row n shows the last eight base-5 digits of a_n, the lowest on the right. The program runs the method, and counts the
digits in which a_n agrees with the root modulo 5^8: 1, 2, 4, 8.
"""

from mhb.figlib import WIDE, figure, tint

D = 8
STEPS, a, e = [2], 2, 1
while e < D:
    e *= 2
    q = 5 ** e
    a = (a - (a * a + 1) * pow(2 * a, -1, q)) % q
    STEPS.append(a)
assert STEPS == [2, 7, 182, 280182]
digits = lambda a: [a // 5 ** i % 5 for i in range(D)]   # the lowest digit first
ROOT = digits(STEPS[-1])
assert (STEPS[-1] ** 2 + 1) % 5 ** D == 0 and ROOT == [2, 1, 2, 1, 3, 4, 2, 3]
RIGHT = [next((i for i in range(D) if digits(a)[i] != ROOT[i]), D) for a in STEPS]
assert RIGHT == [1, 2, 4, 8]

ALT = ("Four rows of eight cells with base-5 digits, for a_0 = 2, a_1 = 7, a_2 = 182 and a_3 = 280182. The last row reads "
       "3 2 4 3 1 2 1 2. From the right, one cell of the first row is shaded, two of the second, four of the third and all "
       "eight of the last. The other cells have the digit 0.")
COL = "accent"
S = 0.36


@figure("a7-acmp-newton", size=(WIDE, 1.9), alt=ALT)
def newton(c):
    for n, a in enumerate(STEPS):
        y = -n * 0.52
        c.label((-0.2, y), f"a_{n} = {a}", pos="left", size="footnotesize")
        for i, d in enumerate(digits(a)):
            x = (D - 1 - i) * S
            good = i < RIGHT[n]
            box = [(x, y - S / 2), (x + S, y - S / 2), (x + S, y + S / 2), (x, y + S / 2)]
            c.polygon(box, color=tint(COL, 0.35), width=0.5, fill=tint(COL, 0.72) if good else None)
            c.label((x + S / 2, y), str(d), pos="center", size="footnotesize", color="ink" if good else "muted")
