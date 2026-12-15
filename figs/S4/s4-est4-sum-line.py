"""S4, Chapter 11, fig:s4-est4-sum-line. Two estimates of 4872 + 3195 and the sum, on a line from 7800 to 8200:
rounding to the nearest thousand gives 5000 + 3000 = 8000, rounding to the nearest hundred gives
4900 + 3200 = 8100, and the sum is 8067.

Method: the code rounds each number to the nearest thousand and to the nearest hundred, and checks the two
estimates and 4872 + 3195 = 8067.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import dot, line  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

A, B = 4872, 3195


def near(n, p):
    return (n + p // 2) // p * p


T = near(A, 1000) + near(B, 1000)
H = near(A, 100) + near(B, 100)
assert (T, H, A + B) == (8000, 8100, 8067)


@figure("s4-est4-sum-line", size=(FULL, 1.3), alt="A number line from 7800 to 8200 with ticks every 100. Hollow dots mark the estimate 8000, from the nearest thousand, and the estimate 8100, from the nearest hundred. A full dot marks the sum 8067.")
def sum_line(c):
    kid(c)
    X = line(c, 7800, 8200, 100, 10.0 / 400, small=10, size="small", fmt=str)
    dot(c, X(T), 0.0, "5000 + 3000", size="small", hollow=True)
    dot(c, X(H), 0.0, "4900 + 3200", size="small", hollow=True)
    dot(c, X(A + B), 0.0)
    c.segment((X(A + B), 0.12), (X(A + B), 0.75), color="accent", width=0.6)
    c.label((X(A + B), 0.75), "4872 + 3195 = 8067", pos="above", size="small", color="accent", gap=1)
