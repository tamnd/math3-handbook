"""C3, Chapter 2, fig:bks-formats. The range and the unit roundoff of four binary formats.

For double, single, half and bfloat16 the program computes the smallest positive normal number 2^emin, the
largest number (2 - 2^(1-p)) 2^emax and u = 2^-p from p, emin and emax, as Format.MinNormal, Format.Max and
Format.U. It checks the values 65504 and 6.1 10^-5 of half precision, 3.39 10^38 of bfloat16, and that single and
bfloat16 have the same range. Each format is a bar on a scale of powers of ten from its smallest to its largest
normal number; the bar of double is cut at 10^{+-45}, since it runs from 10^-308 to 10^308."""

import math

from _c3 import logaxes
from mhb.figlib import WIDE, figure

FORMATS = [("double", 53, -1022, 1023), ("single", 24, -126, 127), ("bfloat16", 8, -126, 127),
           ("half", 11, -14, 15)]
ROWS = []
for name, p, emin, emax in FORMATS:
    lo, hi = math.ldexp(1, emin), math.ldexp(2 - math.ldexp(1, 1 - p), emax)
    ROWS.append((name, p, math.log10(lo), math.log10(hi)))
assert math.ldexp(2 - 2.0 ** -10, 15) == 65504 and abs(2.0 ** -14 - 6.1035e-5) < 1e-9
assert abs(math.ldexp(2 - 2.0 ** -7, 127) / 3.3895e38 - 1) < 1e-4
assert ROWS[1][2] == ROWS[2][2] and abs(ROWS[1][3] - ROWS[2][3]) < 0.01
CUT = 45

ALT = ("Four horizontal bars on a scale of powers of ten from 10^-45 to 10^45. Double runs off both ends (its range "
       "is 10^-308 to 10^308) with u = 2^-53. Single and bfloat16 run from about 10^-38 to 3.4 times 10^38, with "
       "u = 2^-24 and u = 2^-8. Half runs from 6.1 times 10^-5 to 65504, with u = 2^-11.")


@figure("c3-bks-formats", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def formats(c):
    logaxes(c, -CUT - 3, CUT + 3, 0, 4.4, xlabel="", ylabel="", xticks=[-40, -20, 0, 20, 40], yticks=[], grid=False)
    for i, (name, p, lo, hi) in enumerate(ROWS):
        y = 3.6 - i
        a, b = max(lo, -CUT), min(hi, CUT)
        c.polygon([(a, y - 0.22), (b, y - 0.22), (b, y + 0.22), (a, y + 0.22)], fill="accent" if i != 0 else "muted",
                  color="ink", width=0.3)
        if lo < -CUT:
            c.arrow((a + 4, y), (a - 1.8, y), color="ink")
            c.arrow((b - 4, y), (b + 1.8, y), color="ink")
        c.text((-CUT - 3, y), name, pos="left", size="footnotesize", gap=4)
        c.label((b if i else 0, y + (0.22 if i == 0 else 0)), rf"u = 2^{{-{p}}}", pos="right" if i else "above",
                size="footnotesize", gap=4)
