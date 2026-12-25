"""T3, Chapter 12, fig:anrh-mertens. The quotient M(x)/sqrt(x) for 1 <= x <= 10^6 on a logarithmic axis.

The program sieves mu(n) and checks M(10^3), ..., M(10^6) and that the quotient stays between -1 and 1 for n >= 2."""

import numpy as np

from _anpt import moebius
from mhb.figlib import FULL, figure

N = 10 ** 6
M = np.cumsum(moebius(N))
assert [int(M[10 ** k]) for k in (1, 3, 4, 5, 6)] == [-1, 2, -23, -48, 212]
n = np.arange(1, N + 1)
q = M[1:] / np.sqrt(n)
assert q[0] == 1 and np.abs(q[1:]).max() < 1 and np.abs(q[999:]).max() < 0.473
P = [(0.0, 1.0)]
for k in range(1, 40):                              # small n: each value with its jump
    P += [(np.log10(k + 1), M[k] / np.sqrt(k + 1)), (np.log10(k + 1), M[k + 1] / np.sqrt(k + 1))]
CUT = np.unique(np.round(10 ** np.linspace(np.log10(40), 6, 420)).astype(int))
for a, b in zip(CUT[:-1], CUT[1:]):                 # large n: the least and the largest value of each short range
    part = q[a - 1:b]
    for i in sorted((int(part.argmin()), int(part.argmax()))):
        P.append((np.log10(a + i), part[i]))
ALT = ("A ragged curve over a logarithmic axis from 1 to one million. It starts at 1, falls to about minus 0.9 near x = 5, and then "
       "waves up and down. From about x = 100 on it stays between about minus one half and one half. Dashed lines at 1 and minus 1 bound it.")


@figure("t3-anrh-mertens", size=(FULL, 2.5), aspect="auto", alt=ALT)
def mertens(c):
    c.axes(0, 6, -1.1, 1.15, xlabel="", ylabel=r"M(x)/\sqrt{x}", xticks=[1, 2, 3, 4, 5, 6], yticks=[-1, -0.5, 0.5, 1], origin=(0, 0),
           over=0.12, zero="", bare=tuple(f"x{k}" for k in range(1, 7)))
    c.label((6.12, 0), "x", pos="right", gap=2)   # past the arrow, so that it stays clear of the last tick
    c.label((0, -1.1), "1", pos="below", size="footnotesize")
    for k in range(1, 7):
        c.label((k, -1.1), f"10^{k}", pos="below", size="footnotesize")
    for y in (1, -1):
        c.segment((0, y), (6, y), color="muted", dash="dashed", width=0.6)
    c.curve(P, color="series1", width=0.7)
