"""A20, Chapter 5, fig:afla-cocycle. The values psi(t^m x, t^n y) = m delta_{m,-n} (x | y) of the cocycle psi on the
window |m|, |n| <= 4, with (x | y) = 1. The program computes psi(m, n) = Res(d(t^m)/dt * t^n) as the coefficient of
t^{-1} in m t^{m-1} t^n, and checks: psi is m on the line m + n = 0 and 0 elsewhere, and psi(m, n) = -psi(n, m). A
filled dot carries the value on the line m + n = 0; a small hollow dot marks the value 0."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

W = 4


def residue(m, n):
    """Res of d(t^m)/dt * t^n: the coefficient of t^{-1} in m t^(m - 1 + n)."""
    return m if m - 1 + n == -1 else 0


PSI = {(m, n): residue(m, n) for m in range(-W, W + 1) for n in range(-W, W + 1)}
assert all(PSI[m, n] == (m if m + n == 0 else 0) for m, n in PSI)
assert all(PSI[m, n] == -PSI[n, m] for m, n in PSI)

ALT = ("A square grid of dots with the horizontal coordinate m and the vertical coordinate n, both from -4 to 4. "
       "The dots on the line m + n = 0, from (-4, 4) down to (4, -4), are filled and carry the numbers -4, -3, ..., 4, "
       "the values of psi. All other dots are small and hollow, where psi is 0. The axes are labelled m and n.")


@figure("a20-afla-cocycle", size=(3.6, 3.4), aspect="equal", alt=ALT)
def draw(c):
    c.view(-5.6, 5.4, -5.3, 5.2)
    c.segment((-4.7, 0), (4.7, 0), color="muted", width=0.5)
    c.segment((0, -4.7), (0, 4.7), color="muted", width=0.5)
    c.label((4.7, 0), "m", pos="right", size="footnotesize")
    c.label((0, 4.7), "n", pos="above", size="footnotesize")
    for (m, n), v in PSI.items():
        if m + n == 0:
            continue
        c.point((m, n), r=1.2, hollow=True)
    c.segment((-4.5, 4.5), (4.5, -4.5), color="accent", width=0.6)
    for m in range(-W, W + 1):
        c.point((m, -m), r=2.2)
        if m != 0:
            c.label((m, -m), str(PSI[m, -m]), pos="above right", size="scriptsize")
    c.label((0, 0), "0", pos="below left", size="scriptsize")
