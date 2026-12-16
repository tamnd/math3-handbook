"""D12, Chapter 5, fig:ufd-ackermann. The values A_k(j) for k <= 3 and j <= 6 on a log* scale.

A_0(j) = j + 1 and A_k(j) = A_{k-1}^{(j+1)}(j). The program computes A_0, A_1 and A_2 exactly and checks the closed
forms A_1(j) = 2j + 1 and A_2(j) = 2^(j+1)(j+1) - 1 and the values A_3(0) = 1 and A_3(1) = 2047. Larger values are
kept as towers (h, v), the number 2^2^...^v with h twos and v <= 64. A number above 2^64 has h >= 2, and then A_2
adds one level to the tower up to a relative error below 2^-50 in the top. The scale is the smooth form of log*:
s(x) = x - 1 for 0 < x <= 1 and s(x) = 1 + s(log2 x) for x > 1, so s(t(j)) = j. The program checks that, and that
s(A_4(1)) lies near 2050.
"""

import math

from mhb.figlib import FULL, figure

LIM = 64.0


def norm(h, v):
    """The tower (h, v) with the top v at most 64."""
    while v > LIM:
        v = math.log2(v)
        h += 1
    return h, v


def a2(x):
    h, v = x
    if h == 0:
        return norm(0, 2.0 ** (v + 1) * (v + 1) - 1)
    if h == 1:
        x = 2.0 ** v
        return norm(1, x + 1 + math.log2(x + 1))
    return h + 1, v


def slog(x):
    h, v = x
    while v > 1:
        v = math.log2(v)
        h += 1
    return h + v - 1


def a3(j):
    x = (0, float(j))
    for _ in range(j + 1):
        x = a2(x)
    return x


def ack(k, j):
    if k == 0:
        return j + 1
    x = j
    for _ in range(j + 1):
        x = ack(k - 1, x)
    return x


assert all(ack(1, j) == 2 * j + 1 for j in range(10))
assert all(ack(2, j) == 2 ** (j + 1) * (j + 1) - 1 for j in range(8))
assert ack(3, 0) == 1 and ack(3, 1) == 2047 and a3(1) == norm(0, 2047.0)
T = [1, 2, 4, 16, 65536]
assert all(abs(slog((0, float(t))) - j) < 1e-12 for j, t in enumerate(T))
A4 = norm(0, 2047.0)
for _ in range(2048):
    A4 = a2(A4)
S4 = slog(A4)
assert 2049 < S4 < 2052
J = range(7)
CURVES = [[slog((0, float(ack(k, j)))) for j in J] for k in range(3)] + [[slog(a3(j)) for j in J]]
assert all(abs(CURVES[3][j + 1] - CURVES[3][j] - 1) < 0.6 for j in range(2, 6))
YMAX = 10.5
NUDGE = [-0.25, 0.12, 0, 0]
assert max(CURVES[3]) < YMAX

ALT = ("A plot of the smooth log star of A_k(j) against j from 0 to 6, with one broken line for each k from 0 to 3. "
       "The lines for A_0, A_1 and A_2 stay below about 4. The line for A_3 starts at 0, jumps to about 3.8 at j = 1 "
       "(the value 2047), and then climbs about one unit for each step of j, to about 10 at j = 6. An arrow at the "
       "top points up to A_4(1), whose value on this scale is about 2050.")


@figure("d12-ufd-ackermann", size=(FULL, 2.4), alt=ALT, aspect="auto")
def ackermann(c):
    c.axes(0, 6.4, 0, YMAX, xlabel="j", ylabel="", xticks=list(J), yticks=[0, 2, 4, 6, 8, 10], over=0.15,
           grid=True)
    for k, ys in enumerate(CURVES):
        col = f"series{k + 1}"
        c.path(list(zip(J, ys)), color=col, width=1.1)
        for j, y in zip(J, ys):
            c.point((j, y), color=col, r=1.4)
        c.label((6.1, ys[-1] + NUDGE[k]), f"A_{k}", pos="right", color=col, size="footnotesize")
    c.arrow((2.6, 8.8), (2.6, YMAX), color="series5", width=1.0)
    c.label((2.6, 9.5), rf"A_4(1)\text{{: about {round(S4)}}}", pos="right", color="series5", size="footnotesize")
    c.text((0.1, YMAX), "smooth log* of the value", pos="right", size="footnotesize")
