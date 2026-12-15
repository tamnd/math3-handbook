"""T1, Chapter 12, fig:oly-lte. The exponent of 3 in 2^n - (-1)^n.

For a = 2 and b = -1 the prime 3 divides a - b = 3 and not ab, so the lifting the exponent lemma gives
v_3(2^n - (-1)^n) = v_3(3) + v_3(n) = 1 + v_3(n). The bars are v_3(2^n - (-1)^n), computed from the integers for
n = 1, ..., 40, and the dots are 1 + v_3(n). The program checks that they agree for every n up to 200.
"""

from mhb.figlib import FULL, figure


def v(x, p):
    k = 0
    while x % p == 0:
        x, k = x // p, k + 1
    return k


N = 40
LEFT = [v(2 ** n - (-1) ** n, 3) for n in range(1, N + 1)]
assert all(v(2 ** n - (-1) ** n, 3) == 1 + v(n, 3) for n in range(1, 201))
assert LEFT[26] == 4 and max(LEFT) == 4

ALT = ("A bar chart for n from 1 to 40. Most bars have height 1; the bars at multiples of 3 rise to 2, those at 9, "
       "18 and 36 to 3, and the bar at 27 to 4. A dot sits on top of each bar, at 1 plus the exponent of 3 in n.")


@figure("t1-oly-lte", size=(FULL * 0.85, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, N + 0.5, 0, 4.5, xlabel="n", ylabel="", xticks=[1, 9, 18, 27, 36], yticks=[1, 2, 3, 4], over=1)
    for n, h in enumerate(LEFT, start=1):
        c.region([(n - 0.35, 0), (n + 0.35, 0), (n + 0.35, h), (n - 0.35, h)], color="series1", k=0.45)
        c.point((n, 1 + v(n, 3)), color="series2", r=1.1)
    c.label((N + 0.5, 4.3), r"v_3(2^n - (-1)^n)", pos="left", size="scriptsize", color="series1")
    c.label((N + 0.5, 3.6), r"\bullet\ 1 + v_3(n)", pos="left", size="scriptsize", color="series2")
