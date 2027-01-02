"""A20, Chapter 6, fig:ihwm-unitary. The constant c_alpha = 2(rho | alpha) - (alpha | alpha) for the positive roots
alpha = m alpha_1 + n delta of affine sl2 of height m + 2n at most 12, with the normalized form and
rho = 2 Lambda_0 + alpha_1 / 2. By the light cone formula |x alpha_1 + y delta + z Lambda_0|^2 = 2x^2 + 2yz,
(rho | alpha) = m + 2n, so c_alpha = 2m + 4n - 2m^2. Checked: c = 0 exactly at the simple roots alpha_0 = -alpha_1 + delta
and alpha_1; the real roots lie on c = 2(ht - 1); the imaginary roots n delta lie on c = 2 ht."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from fractions import Fraction  # noqa: E402

A = ((2, -2), (-2, 2))          # A_1^(1), indices 0 and 1


H = 12


def ip(p, q):
    """(x alpha_1 + y delta + z Lambda_0 | x' alpha_1 + y' delta + z' Lambda_0) = 2xx' + yz' + zy'."""
    return 2 * p[0] * q[0] + p[1] * q[2] + p[2] * q[1]


RHO = (Fraction(1, 2), 0, 2)
REAL = [(1, n) for n in range(0, 7)] + [(-1, n) for n in range(1, 7)]
IMAG = [(0, n) for n in range(1, 7)]


def c_of(r):
    a = (r[0], r[1], 0)
    return 2 * ip(RHO, a) - ip(a, a), r[0] + 2 * r[1]


PR = sorted(c_of(r)[::-1] for r in REAL if c_of(r)[1] <= H)
PI = sorted(c_of(r)[::-1] for r in IMAG if c_of(r)[1] <= H)
assert [p for p in PR + PI if p[1] == 0] == [(1, 0), (1, 0)]
assert all(c == 2 * (h - 1) for h, c in PR) and all(c == 2 * h for h, c in PI)
assert len(PR) == 12 and len(PI) == 6

ALT = ("Axes: height from 0 to 12 to the right, the constant c from 0 to 24 upward. Two parallel lines c = 2(ht - 1) "
       "and c = 2 ht. Dots on the lower line at the odd heights 1, 3, ..., 11, two roots at each: c = 0 at height 1, "
       "then 4, 8, ..., 20. Squares on the upper line at the even heights 2, 4, ..., 12, with c = 4, 8, ..., 24.")


@figure("a20-ihwm-unitary", size=(FULL, 2.6), panels=1, aspect="auto", alt=ALT)
def draw(c):
    c.view(-0.8, 13.6, -2.8, 26.5)
    c.segment((0, 0), (13, 0), color="muted", width=0.5)
    c.segment((0, 0), (0, 25.5), color="muted", width=0.5)
    c.label((13, 0), r"\mathrm{ht}\,\alpha", pos="right", size="scriptsize")
    c.label((0, 25.5), r"c_\alpha", pos="above", size="scriptsize")
    for k in range(2, 13, 2):
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=3.0)
    for k in range(8, 25, 8):
        c.label((0, k), str(k), pos="left", size="scriptsize", gap=3.0)
    c.segment((1, 0), (13, 24), color="accent", width=0.5, dash="dashed")
    c.segment((0, 0), (12.75, 25.5), color="muted", width=0.5, dash="dashed")
    for (h, v) in PR:
        c.point((h, v), r=2.0)
    for (h, v) in PI:
        d = 0.09
        c.polygon([(h - d, v - 0.37), (h + d, v - 0.37), (h + d, v + 0.37), (h - d, v + 0.37)], fill="ink", width=0.3)
    c.label((11, 20), r"\pm\alpha_1 + n\delta", pos="below right", size="scriptsize", halo=True)
    c.label((9, 18), r"n\delta", pos="above left", size="scriptsize", halo=True)
