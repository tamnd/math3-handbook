"""C3, Chapter 2, fig:bks-floats. The numbers of a toy binary format with a significand of 3 bits.

The format has p = 3 and the exponents -1 to 2 of the normal numbers, so its positive normal numbers are
(1, 1.25, 1.5, 1.75) times 2^e for e = -1, 0, 1, 2, from 0.5 to 7, and its subnormal numbers are 0.125, 0.25
and 0.375. The program lists them with the Python copy of Format.Round (each number rounds to itself), checks
that there are 16 normal and 3 subnormal numbers, that the gap is 2^(e-2) in [2^e, 2^(e+1)), that the largest
number is 7, and that the relative gap divided by 2 never exceeds u = 2^-3 = 0.125."""

from _c3 import round_format
from mhb.figlib import WIDE, figure

P, EMIN, EMAX = 3, -1, 2
NORMAL = [m * 2.0 ** e for e in range(EMIN, EMAX + 1) for m in (1, 1.25, 1.5, 1.75)]
SUB = [0.125, 0.25, 0.375]
ALL = [0.0] + SUB + NORMAL
assert len(NORMAL) == 16 and max(NORMAL) == 7 and all(round_format(v, P, EMIN, EMAX) == v for v in ALL)
for a, b in zip(ALL, ALL[1:]):
    if a >= 0.5:
        e = 0
        while 2.0 ** (e + 1) <= a:
            e += 1
        while 2.0 ** e > a:
            e -= 1
        assert b - a == 2.0 ** (e - 2), (a, b)
        assert (b - a) / 2 / a <= 0.125
assert round_format(7.5, P, EMIN, EMAX) == float("inf") and round_format(7.49, P, EMIN, EMAX) == 7

ALT = ("A number line from 0 to 7 with a tick at each number of the toy format. Between 0 and 0.5 the three "
       "subnormal numbers 0.125, 0.25 and 0.375 are grey. From 0.5 on there are four numbers in each interval from a "
       "power of 2 to the next, so the gap is 0.125 in [0.5, 1), 0.25 in [1, 2), 0.5 in [2, 4) and 1 in [4, 8). "
       "Braces mark the last three gaps.")


@figure("c3-bks-floats", size=(WIDE, 1.3), aspect="auto", alt=ALT)
def floats(c):
    c.path([(-0.2, 0), (7.6, 0)], color="ink", width=0.5, arrow="->")
    for v in ALL:
        sub = 0 < v < 0.5
        c.segment((v, -0.12), (v, 0.12), color="muted" if sub else "accent", width=0.9)
    for v in [0, 1, 2, 3, 4, 5, 6, 7]:
        c.label((v, -0.12), f"{v}", pos="below", size="footnotesize", gap=2)
    c.label((0.5, -0.12), "0.5", pos="below", size="scriptsize", gap=2)
    for a, b, g in [(1, 2, "0.25"), (2, 4, "0.5"), (4, 7, "1")]:
        c.brace((a, 0.2), (b, 0.2), label=r"\text{gap } " + g, size="footnotesize")
    c.text((0.25, 0.25), "subnormal", pos="above", size="scriptsize", color="muted", gap=2)
