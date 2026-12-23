"""T3, Chapter 5, fig:anpr-positivity. The numbers r(n), the sum of chi_{-4}(d) over the divisors d of n, for n <= 60.

The program checks that r(n) >= 0 for all n and r(n) >= 1 for the squares, and that r(n) is a quarter of the number of
pairs of integers (x, y) with x^2 + y^2 = n."""

from math import isqrt

from mhb.figlib import FULL, figure, tint

N = 60
R = [0] + [sum((0, 1, 0, -1)[d % 4] for d in range(1, n + 1) if n % d == 0) for n in range(1, N + 1)]
SQUARES = [m * m for m in range(1, isqrt(N) + 1)]
assert min(R) >= 0 and all(R[n] >= 1 for n in SQUARES) and max(R) == 3
for n in range(1, N + 1):
    assert 4 * R[n] == sum(x * x + y * y == n for x in range(-8, 9) for y in range(-8, 9))
ALT = ("Bars of height r(n) for n from 1 to 60. The heights are 0, 1, 2 and 3. Filled bars with a dot on top stand at the "
       "squares 1, 4, 9, 16, 25, 36 and 49, with the height 1 except for the height 3 at 25. The other bars are not filled, "
       "and many numbers, such as 3, 6, 7 and 11, have no bar.")


@figure("t3-anpr-positivity", size=(FULL * 0.95, 1.7), aspect="auto", alt=ALT)
def positivity(c):
    c.axes(0, 60.8, 0, 3, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50, 60], yticks=[1, 2, 3], over=0.35, zero="")
    for n in range(1, N + 1):
        if R[n] == 0:
            continue
        box = [(n - 0.33, 0), (n + 0.33, 0), (n + 0.33, R[n]), (n - 0.33, R[n])]
        if n in SQUARES:
            c.polygon(box, fill=tint("accent", 0.35), color="accent", width=0.6)
            c.point((n, R[n]), color="accent", r=1.9)
        else:
            c.polygon(box, color="muted", width=0.6)
