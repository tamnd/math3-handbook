"""T2, Chapter 9, fig:cyfd-descent. One step of the descent for x^3 + y^3 = u z^3, drawn for v(z) = 3.

The program follows the exponents of lambda: 3v - 2, 1, 1 in the three factors, then division by lambda, then cube roots.
It checks them for all v from 2 to 20, and for numbers: x + y, x + omega y, x + omega^2 y with x = 1 and y = 8, 26 and 80
have the exponents of a number that is divisible by lambda^2, 1 and 1.
"""

from mhb.figlib import FULL, figure, tint


def v3(n):
    k = 0
    while n % 3 == 0:
        n, k = n // 3, k + 1
    return k


for v in range(2, 21):
    first, rest = (3 * v - 2, 1, 1), (3 * v - 3, 0, 0)
    assert sum(first) == 3 * v and all(a - 1 == b for a, b in zip(first, rest)) and [r // 3 for r in rest] == [v - 1, 0, 0]
for y in (8, 26, 80):                                # v(n) = v3(norm of n); the norm of 1 + omega y is 1 - y + y^2
    assert 2 * v3(1 + y) >= 2 and v3(1 - y + y * y) == 1

V = 3
ROWS = [("x + y", 3 * V - 2, r"\varepsilon_1 a^3", "a"), (r"x + \omega y", 1, r"\varepsilon_2 b^3", "b"),
        (r"x + \omega^2 y", 1, r"\varepsilon_3 c^3", "c")]
B = 0.36

ALT = ("Three rows for the factors x + y, x + omega y and x + omega^2 y, with seven, one and one small boxes for the "
       "factors lambda. After division by lambda there are six, none and none. After the cube roots a has two boxes, and b "
       "and c have none. The new equation is b^3 + epsilon c^3 = u_1 a^3.")


@figure("t2-cyfd-descent", size=(FULL, 2.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.9, 13.2, -1.0, 3.35)

    def boxes(x, y, n):
        for k in range(n):
            x0 = x + k * B
            c.polygon([(x0 + 0.03, y - 0.2), (x0 + B - 0.03, y - 0.2), (x0 + B - 0.03, y + 0.2), (x0 + 0.03, y + 0.2)],
                      fill=tint("accent", 0.55), color="accent", width=0.4)
        if not n:
            c.label((x + 0.18, y), "-", pos="center", size="footnotesize")

    for (x, title) in ((0.6, r"3v(z) - 2,\ 1,\ 1"), (6.2, r"3v(z) - 3,\ 0,\ 0"), (11.3, r"v(z) - 1,\ 0,\ 0")):
        c.label((x + 0.6, 3.0), title, pos="center", size="scriptsize", color="accent")
    for k, (name, n, cube, root) in enumerate(ROWS):
        y = 2.2 - 0.75 * k
        c.label((-0.95, y), name, pos="center", size="footnotesize")
        boxes(0.0, y, n)
        c.label((5.0, y), cube, pos="center", size="footnotesize")
        boxes(5.75, y, n - 1)
        c.label((10.95, y), root, pos="center", size="footnotesize")
        boxes(11.4, y, (n - 1) // 3)
    for x, name in ((3.35, r"\div \lambda"), (9.35, r"(\cdot)^{1/3}")):
        c.arrow((x, 1.08), (x + 0.95, 1.08), color="ink", width=0.8)
        c.label((x + 0.42, 1.2), name, pos="above", size="scriptsize")
    c.label((5.65, -0.55), r"x^3 + y^3 = uz^3 \quad\longrightarrow\quad b^3 + \varepsilon c^3 = u_1 a^3, \qquad v(a) = v(z) - 1",
            pos="center", size="footnotesize")
