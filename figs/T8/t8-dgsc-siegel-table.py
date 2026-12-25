"""T8, Chapter 5, fig:dgsc-siegel-table. Five shapes (N, M), the exponent M/(N - M) and the bound (9N)^(M/(N-M)).

The program computes the exponents as fractions and the bounds, and compares the bounds with the printed numbers.
"""

from fractions import Fraction

from mhb.figlib import figure, tint

ROWS = [(2, 1, r"18"), (6, 2, r"7.34\ldots"), (4, 3, r"46656"), (20, 10, r"180"), (100, 1, r"1.07\ldots")]
for n, m, s in ROWS:
    v = (9 * n) ** (m / (n - m))
    d = s.removesuffix(r"\ldots")
    assert f"{v:.6f}".startswith(d) if d != s else abs(v - int(s)) < 1e-6 * v
EXP = {(n, m): Fraction(m, n - m) for n, m, _ in ROWS}
assert EXP[(6, 2)] == Fraction(1, 2) and EXP[(4, 3)] == 3 and EXP[(100, 1)] == Fraction(1, 99)

ALT = ("A table with five rows. N = 2, M = 1: exponent 1, bound 18. N = 6, M = 2: exponent 1/2, bound 7.34. N = 4, M = 3: "
       "exponent 3, bound 46656. N = 20, M = 10: exponent 1, bound 180. N = 100, M = 1: exponent 1/99, bound 1.07. A bar in "
       "each row shows the part M of N.")
X = (0.45, 1.3, 3.1, 5.0, 6.5)


@figure("t8-dgsc-siegel-table", size=(5.0, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(0, 7.4, -0.1, 6.3)
    for x, s in zip(X, ("N", "M", r"M : N", r"\tfrac{M}{N-M}", r"(9N)^{M/(N-M)}")):
        c.label((x, 5.75), s, pos="center", size="footnotesize")
    c.segment((0.1, 5.2), (7.3, 5.2), width=0.8)
    for k, (n, m, s) in enumerate(ROWS):
        y = 4.7 - k
        c.label((X[0], y), str(n), pos="center", size="footnotesize")
        c.label((X[1], y), str(m), pos="center", size="footnotesize")
        c.polygon([(2.1, y - 0.2), (4.1, y - 0.2), (4.1, y + 0.2), (2.1, y + 0.2)], fill="white", color="muted", width=0.5)
        w = 2 * m / n
        c.polygon([(2.1, y - 0.2), (2.1 + w, y - 0.2), (2.1 + w, y + 0.2), (2.1, y + 0.2)], fill=tint("series1", 0.4),
                  color="series1", width=0.5)
        e = EXP[(n, m)]
        c.label((X[3], y), str(e) if e.denominator == 1 else rf"\tfrac{{{e.numerator}}}{{{e.denominator}}}", pos="center",
                size="footnotesize")
        c.label((X[4], y), s, pos="center", size="footnotesize")
        if k < 4:
            c.segment((0.1, y - 0.5), (7.3, y - 0.5), color="muted", width=0.3)
