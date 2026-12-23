"""T5, Chapter 7, fig:lrmg-norm. The norm on the levels of the units for Q_2(sqrt 2), with the break t = 2.

The program checks the levels for the elements 1 + sqrt(2)^n with exact integers.
"""

from mhb.figlib import FULL, figure, tint

T, P = 2, 2
PSI = [m if m <= T else T + P * (m - T) for m in range(5)]
assert PSI == [0, 1, 2, 4, 6]


def level_of_norm(n):
    """The valuation of N(1 + sqrt(2)^n) - 1."""
    a, b = (1 + 2 ** (n // 2), 0) if n % 2 == 0 else (1, 2 ** (n // 2))
    x = a * a - 2 * b * b - 1
    return (x & -x).bit_length() - 1


assert [level_of_norm(PSI[m]) for m in (1, 3, 4)] == [1, 3, 4] and level_of_norm(PSI[T]) > T
MAPS = ["x^p", "x^p", r"x^p - \beta x", r"\beta_3x", r"\beta_4x"]

ALT = ("Two rows of boxes. The upper row has the levels 0 to 6 of L, the lower row the levels 0 to 4 of K. Arrows go "
       "from 0 to 0, 1 to 1, 2 to 2, 4 to 3 and 6 to 4. Their labels are x^p, x^p, x^p - beta x, beta_3 x and "
       "beta_4 x. The arrow at level 2 has the accent color. The levels 3 and 5 of L have no arrow.")


@figure("t5-lrmg-norm", size=(FULL, 2.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 13.4, -0.75, 4.05)
    c.text((-0.8, 3.3), "level of $L$", pos="left", size="footnotesize", color="muted", gap=0)
    c.text((-0.8, 0), "level of $K$", pos="left", size="footnotesize", color="muted", gap=0)

    def box(x, y, name, on, mark):
        color = "accent" if mark else "ink" if on else "muted"
        c.rounded_rect(x - 0.5, y - 0.45, x + 0.5, y + 0.45, 0.1, color=color, width=0.9 if on else 0.6,
                       fill=tint("accent", 0.7) if mark else None)
        c.label((x, y), name, pos="center", size="small", color="ink" if on else "muted", gap=0)

    for n in range(7):
        box(2.0 * n, 3.3, str(n), n in PSI, n == T)
    for m, n in enumerate(PSI):
        box(2.0 * n, 0, str(m), True, m == T)
        c.arrow((2.0 * n, 2.75), (2.0 * n, 0.55), color="accent" if m == T else "ink", width=1.0)
        c.label((2.0 * n + 0.12, 1.65), MAPS[m], pos="right", size="scriptsize", gap=0)
