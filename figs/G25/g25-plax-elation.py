"""G25, Chapter 1, fig:plax-elation. The construction of eq:plax-image for an elation.

The axis is the line y = 0, and the centre is C = (0, 0). The program computes Q' = CQ and P'X with X = PQ and l, for the
elation (x, y) -> (x, y) / (1 + t y), and it checks that this map fixes the axis point by point and sends Q to the point
of the construction.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

T = F(-3, 20)


def alpha(p):
    return (p[0] / (1 + T * p[1]), p[1] / (1 + T * p[1]))


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(s, t):
    d = s[0] * t[1] - s[1] * t[0]
    return ((s[1] * t[2] - s[2] * t[1]) / d, (s[2] * t[0] - s[0] * t[2]) / d)


C, P, Q = (F(0), F(0)), (F(1), F(5, 2)), (F(3), F(3, 2))
AXIS = (F(0), F(1), F(0))
P1 = alpha(P)
X = meet(line(P, Q), AXIS)
Q1 = meet(line(C, Q), line(P1, X))
assert Q1 == alpha(Q) and all(alpha((F(k), F(0))) == (k, 0) for k in range(-3, 9))


def f(p):
    return (float(p[0]), float(p[1]))


def beyond(p, q, k):
    return (float(p[0] + k * (q[0] - p[0])), float(p[1] + k * (q[1] - p[1])))


ALT = ("A horizontal line l with the points C at the left and X at the right. Two lines go up from C. The first contains "
       "P and above it P', the second Q and beyond it Q'. The line through P and Q and the line through P' and Q' meet "
       "in X.")


@figure("g25-plax-elation", size=(FULL * 0.75, 2.4), alt=ALT)
def plot(a):
    a.segment((-0.9, 0.0), (float(X[0]) + 0.9, 0.0), width=1.3)
    a.label((float(X[0]) + 0.9, 0.0), "l", pos="right")
    a.segment(f(C), beyond(C, P1, 1.15), color="muted", width=0.8)
    a.segment(f(C), beyond(C, Q1, 1.25), color="muted", width=0.8)
    a.segment(beyond(X, P, 1.12), f(X), width=0.9)
    a.segment(beyond(X, P1, 1.12), f(X), color="accent", width=1.1)
    a.point(f(C), "C", pos="below", r=2.0)
    a.point(f(X), "X", pos="below", r=2.0)
    a.point(f(P), "P", pos=200, r=2.0)
    a.point(f(P1), "P'", pos="right", r=2.0, color="accent")
    a.point(f(Q), "Q", pos="below", r=2.0)
    a.point(f(Q1), "Q'", pos="above", r=2.0, color="accent")
