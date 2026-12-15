"""D1, Chapter 6, fig:rec-growth. Four solutions of linear recurrences on a scale of powers of 2.

The height of a point is log_2 of the value, so a geometric sequence r^n lies on a straight line of slope log_2 r.
The sequences are 2^n (root 2), F_{n+1} (roots phi and psi), (n + 1)^2 (root 1 three times) and n + 1 (root 1
twice). The method: the program computes each sequence by its recurrence, checks it against the closed form, and
checks that the slope of log_2 F_{n+1} between n = 10 and n = 20 is within 0.001 of log_2 phi = 0.694.
"""

import math

from mhb.figlib import WIDE, figure, style

N = 20
PHI = (1 + math.sqrt(5)) / 2


def run(coef, start):
    a = list(start)
    while len(a) <= N:
        a.append(sum(c * a[-1 - i] for i, c in enumerate(coef)))
    return a


SEQ = {"2^n": run([2], [1]),
       "F_{n+1}": run([1, 1], [1, 1]),
       "(n+1)^2": run([3, -3, 1], [1, 4, 9]),
       "n+1": run([2, -1], [1, 2])}
assert SEQ["2^n"] == [2 ** n for n in range(N + 1)]
assert SEQ["(n+1)^2"] == [(n + 1) ** 2 for n in range(N + 1)]
assert SEQ["n+1"] == [n + 1 for n in range(N + 1)]
F = SEQ["F_{n+1}"]
assert abs((math.log2(F[20]) - math.log2(F[10])) / 10 - math.log2(PHI)) < 1e-3

ALT = ("A plot of the base 2 logarithm against n from 0 to 20. The values of 2 to the n lie on a straight line to "
       "2 to the 20. The Fibonacci numbers lie near a lower straight line. The values of (n + 1) squared and of "
       "n + 1 rise fast at first and then flatten.")


@figure("d1-recurrence-growth", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def growth(c):
    c.axes(0, 21, 0, 20, xlabel="n", ylabel="", xticks=[0, 5, 10, 15, 20], yticks=[5, 10, 15, 20],
           yticklabels=["2^{5}", "2^{10}", "2^{15}", "2^{20}"], zero="")
    for k, (name, a) in enumerate(SEQ.items()):
        pts = [(n, math.log2(a[n])) for n in range(N + 1)]
        col = f"series{k + 1}"
        c.polyline(pts, color=col, width=style.VECTOR)
        for p in pts[::2]:
            c.point(p, color=col, r=1.2)
        c.label(pts[-1], name, pos="right", color=col, size="footnotesize")
