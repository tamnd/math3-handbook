"""T8, Chapter 8, fig:drot-cube-root. The first hundred partial quotients of 2^(1/3) and the law of Gauss and Kuzmin.

The program computes the quotients with integers from x^3 - 2.
"""

from math import log2

from mhb.figlib import figure, tint


def quotients(count):
    """Partial quotients of the root of x^3 - 2 above 1: f(x) becomes -x^3 f(a + 1/x)."""
    a3, a2, a1, a0 = 1, 0, 0, -2
    out = []
    for _ in range(count):
        a = 1
        while ((a3 * (a + 1) + a2) * (a + 1) + a1) * (a + 1) + a0 <= 0:
            a += 1
        out.append(a)
        b0 = ((a3 * a + a2) * a + a1) * a + a0
        b1 = (3 * a3 * a + 2 * a2) * a + a1
        b2 = 3 * a3 * a + a2
        a3, a2, a1, a0 = -b0, -b1, -b2, -a3
    return out


A = quotients(100)
assert A[:15] == [1, 3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2] and A[35] == 534 == max(A)
FREQ = [A.count(k) / 100 for k in range(1, 10)] + [sum(a >= 10 for a in A) / 100]
LAW = [log2(1 + 1 / (k * (k + 2))) for k in range(1, 10)] + [log2(11 / 10)]
assert FREQ[0] == 0.39 and abs(sum(LAW) - 1) < 1e-12 and abs(sum(FREQ) - 1) < 1e-12
NAMES = [str(k) for k in range(1, 10)] + [r"\geq 10"]
assert FREQ[9] == 0.16 == sorted(FREQ)[-2]

ALT = ("Ten bars for the values 1 to 9 and at least 10, with one point for each bar. The first bar has the height 0.39 and its point is "
       "a little higher, at 0.415. The bars and the points fall quickly to the right. The last bar, for 10 and more, is "
       "the second highest with 0.16, and its point is at 0.138.")


@figure("t8-drot-cube-root", size=(4.6, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.9, 11.3, -0.06, 0.47)
    c.axes(0, 10.9, 0, 0.45, xlabel="", ylabel="", xticks=[], yticks=[0.1, 0.2, 0.3, 0.4], origin=(0, 0), zero="", over=0)
    for k in range(10):
        x = k + 0.75
        if FREQ[k]:
            c.polygon([(x - 0.33, 0), (x + 0.33, 0), (x + 0.33, FREQ[k]), (x - 0.33, FREQ[k])], fill=tint("series1", 0.5),
                      color="series1", width=0.7)
        c.label((x, 0), NAMES[k], pos="below", size="footnotesize")
        c.point((x, LAW[k]), color="series2", r=2)
