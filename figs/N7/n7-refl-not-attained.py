"""N7, Chapter 6, fig:refl-not-attained. Two functionals of the norm 1 that do not attain it.

Left: in c_0, phi_a with a_k = 2^{-k} has the values phi_a(x^(n)) = 1 - 2^{-n} at the vectors x^(n) with the first n
terms 1 and the rest 0. Right: in C[0, 1], phi(f) = int_0^{1/2} f - int_{1/2}^1 f has phi(h_n) = 1 - 1/(2n) for the
ramp h_n, which is 1 up to 1/2 - 1/(2n), -1 after 1/2 + 1/(2n) and linear between. The program checks both formulas,
the second one with exact integrals of the piecewise linear h_n.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def h(n, t):
    lo, hi = Q(1, 2) - Q(1, 2 * n), Q(1, 2) + Q(1, 2 * n)
    if t <= lo:
        return Q(1)
    if t >= hi:
        return Q(-1)
    return 1 - 2 * (t - lo) / (hi - lo)


def phi(n):
    # h_n is linear between the corners, so the trapezoid rule over them is exact
    pts = sorted({Q(0), Q(1, 2) - Q(1, 2 * n), Q(1, 2), Q(1, 2) + Q(1, 2 * n), Q(1)})
    total = Q(0)
    for a, b in zip(pts, pts[1:]):
        sign = 1 if b <= Q(1, 2) else -1
        total += sign * (b - a) * (h(n, a) + h(n, b)) / 2
    return total


for n in (1, 2, 4, 8, 16):
    assert phi(n) == 1 - Q(1, 2 * n)
VALS = []
for n in range(1, 9):
    v = sum(Q(1, 2 ** k) for k in range(1, n + 1))
    assert v == 1 - Q(1, 2 ** n)
    VALS.append(float(v))

ALT = ("Two panels. Left: dots for n from 1 to 8 at the heights 1 - 2^{-n}, rising from 1/2 towards a dashed line "
       "at height 1. Right: on the interval from 0 to 1, three ramps that are 1 on the left, -1 on the right, and "
       "linear across a middle piece that gets shorter: the whole interval for n = 1, the middle half for n = 2, "
       "the middle quarter for n = 4. A dashed step function jumps from 1 to -1 at 1/2.")


@figure("n7-refl-not-attained", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def not_attained(left, right):
    left.axes(0, 9, 0, 1.15, xlabel="n", ylabel="", xticks=[1, 2, 4, 6, 8], yticks=[0.5, 1], over=0.6)
    left.segment((0, 1), (9, 1), color="series2", width=0.7, dash="dashed")
    for n in range(1, 9):
        left.point((n, VALS[n - 1]), r=1.2, color="series1")
    left.caption = r"$\varphi_a(x^{(n)})$ in $c_0$"
    right.axes(0, 1.05, -1.25, 1.25, xlabel="t", ylabel="", xticks=[0.25, 0.75, 1], yticks=[-1, 1], over=0.08)
    right.path([(0, 1), (0.5, 1)], color="ink", width=0.7, dash="dashed")
    right.path([(0.5, -1), (1, -1)], color="ink", width=0.7, dash="dashed")
    for n, colour in ((1, "muted"), (2, "series2"), (4, "series1")):
        lo, hi = 0.5 - 1 / (2 * n), 0.5 + 1 / (2 * n)
        right.path([(0, 1), (lo, 1), (hi, -1), (1, -1)], color=colour, width=0.9)
        y = {1: 0.3, 2: 0.5, 4: 0.85}[n]
        right.label((0.5 - y / (2 * n), y), f"h_{n}", pos="left", size="scriptsize", color=colour)
    right.caption = r"$h_n$ in $C[0, 1]$"
