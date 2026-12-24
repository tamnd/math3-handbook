"""T8, Chapter 4, fig:dlwt-size. The two bounds for |N| in the false relation 2 + e^(sqrt2) + e^(-sqrt2) = 0.

Lower bound ((p-1)!)^3. Upper bound (4 sqrt2 e^(sqrt2) (2 sqrt2)^(3p-1))^3: the coefficients 2, 1, 1 have the sum 4, a path has
a length of at most sqrt2, and the polynomial f_i has 3p - 1 factors of absolute value at most 2 sqrt2. The program works with
decimal logarithms and checks that the order changes between the primes 61 and 67.
"""

from math import e, factorial, log10, sqrt

from mhb.figlib import figure

R = sqrt(2)


def upper(p):
    return 3 * (log10(4 * R) + R * log10(e) + (3 * p - 1) * log10(2 * R))


def lower(p):
    return 3 * log10(factorial(p - 1))


PRIMES = [p for p in range(3, 100) if all(p % q for q in range(2, p))]
assert (round(upper(61), 2), round(lower(61), 2)) == (250.64, 245.76)
assert (round(upper(67), 2), round(lower(67), 2)) == (275.03, 278.21)
assert all((lower(p) > upper(p)) == (p >= 67) for p in PRIMES)

ALT = ("Two rows of points over the primes p from 3 to 97. The bound from above lies on a line and is higher at the start. The "
       "cube of (p - 1)! curves up and is higher from p = 67 on.")


@figure("t8-dlwt-size", size=(4.55, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-10, 108, -45, 490)
    c.axes(0, 100, 0, 450, xlabel="p", ylabel=r"\log_{10}", xticks=[20, 40, 60, 80, 100], yticks=[100, 200, 300, 400], over=0,
           zero="")
    c.segment((67, 0), (67, lower(67)), color="muted", width=0.5, dash="dashed")
    for g, col, dash in ((upper, "series1", "solid"), (lower, "series2", "dashed")):
        c.path([(p, g(p)) for p in PRIMES], color=col, width=0.8, dash=dash)
        for p in PRIMES:
            c.point((p, g(p)), color=col, r=1.5)
    c.text((40, upper(40) + 22), "bound from above", pos="above left", color="series1", size="footnotesize")
    c.label((74, 230), r"\bigl((p-1)!\bigr)^3", pos="right", color="series2", size="footnotesize")
    c.label((67, 0), "67", pos="above right", color="muted", size="footnotesize")
