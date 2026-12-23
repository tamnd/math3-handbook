"""T3, Chapter 9, fig:anex-divisor-error. The error in the divisor problem up to 10^5 with x^(1/3) and x^(1/4).

The program sums tau(n) and checks the error at 10^4, 20.283, the largest value, 85.194 at
x = 97020, a number with 108 divisors, and the smallest one, -76.377 to the left of x = 83160, which has 128."""

import numpy as np

from mhb.figlib import FULL, figure

GAMMA, N, BINS = 0.5772156649015329, 100000, 1000
tau = np.zeros(N + 1)
for d in range(1, N + 1):
    tau[d::d] += 1
n = np.arange(1, N + 1)
T = np.cumsum(tau[1:])
main = lambda x: x * (np.log(x) + 2 * GAMMA - 1)
up = T - main(n)                        # the value at n, the top of a jump
down = T[:-1] - main(n[1:])             # the limit from the left at n + 1
assert abs(up[9999] - 20.283) < 1e-3
i, j = int(up.argmax()), int(down.argmin())
assert (i + 1, tau[i + 1]) == (97020, 108) and abs(up[i] - 85.194) < 1e-3
assert (j + 2, tau[j + 2]) == (83160, 128) and abs(down[j] + 76.377) < 1e-3
PTS = []
for k in range(BINS):                   # the largest and the smallest value on each part
    a, b = k * N // BINS, (k + 1) * N // BINS
    i, j = a + int(np.argmin(down[a:b - 1])), a + int(np.argmax(up[a:b]))
    PTS += sorted([(int(n[i]) + 1, float(down[i])), (int(n[j]), float(up[j]))])
X = np.concatenate([np.linspace(0, 1500, 40), np.linspace(2000, N, 80)])
ALT = ("A graph for x from 0 to 100000 with a dense jagged band round the axis. Two solid curves at plus and minus the fourth "
       "root of x reach 17.8, and the band goes well beyond them. It fills the space between two dashed curves at plus and "
       "minus the cube root of x, which reach 46.4. Many thin peaks go beyond these too. The highest, near 85, are at the right.")


@figure("t3-anex-divisor-error", size=(FULL, 2.5), aspect="auto", alt=ALT)
def error(c):
    # the unit of the x axis is 1000, so that both axes go past their range by the same `over`
    ticks = [25, 50, 75, 100]
    c.axes(0, N / 1000, -90, 90, xlabel="x", ylabel=r"\Delta(x)", xticks=ticks, yticks=[-80, -40, 40, 80], over=5, zero="0",
           bare=[f"x{k}" for k in ticks])
    for k in ticks:
        c.label((k, -90), str(1000 * k), pos="below", size="footnotesize")
    c.curve([(x / 1000, y) for x, y in PTS], color="series1", width=0.4)
    for s in (-1, 1):
        c.curve([(x / 1000, s * x ** (1 / 3)) for x in X], color="series2", width=1.0, dash="dashed")
        c.curve([(x / 1000, s * x ** 0.25) for x in X], color="series3", width=1.0)
    c.label((101, 46), "x^{1/3}", pos="right", size="footnotesize", color="series2")
    c.label((101, 20), "x^{1/4}", pos="right", size="footnotesize", color="series3")
