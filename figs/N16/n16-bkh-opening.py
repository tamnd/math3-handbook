"""N16, Chapter 3, fig:bkh-opening. The share of the digit 1 among the first N binary digits of four numbers.

The digits of 1/3, 1/7 and sqrt(2) - 1 come from integer arithmetic. Digit n of the fourth number is 1 if n is in
[4^j, 2 * 4^j) for some j. The program asserts the shares in the table of the text.
"""

import math

from mhb.figlib import FULL, figure

N = 10 ** 4


def digits(numerator, denominator):
    q = (numerator << N) // denominator
    return [int(b) for b in bin(q)[2:].rjust(N, "0")]


def root_digits():
    q = math.isqrt(2 << (2 * N)) - (1 << N)
    return [int(b) for b in bin(q)[2:].rjust(N, "0")]


def shares(d):
    out, s = [], 0
    for n, b in enumerate(d, 1):
        s += b
        out.append(s / n)
    return out


BLOCKS = [int(any(4 ** j <= n < 2 * 4 ** j for j in range(8))) for n in range(1, N + 1)]
THIRD, SEVENTH, ROOT, BLOCK = map(shares, (digits(1, 3), digits(1, 7), root_digits(), BLOCKS))
for run, want in ((THIRD, (0.5, 0.5, 0.5, 0.5)), (SEVENTH, (0.3, 0.33, 0.333, 0.3333)),
                  (ROOT, (0.4, 0.53, 0.493, 0.5031)), (BLOCK, (0.5, 0.58, 0.341, 0.5461))):
    for k, w in enumerate(want, 1):
        assert abs(run[10 ** k - 1] - w) < 5e-5

ALT = ("Two panels with the share of the digit 1 against N from 1 to 10000 on a logarithmic scale. Left, the share for "
       "1/3 settles at one half and the share for 1/7 at one third. Right, the share for the square root of 2 minus 1 "
       "comes close to one half, and the share for the number with blocks swings between one third and two thirds.")


def thin(run):
    keep = sorted({round(10 ** (k / 90)) for k in range(361)} | {2 * 4 ** j - 1 for j in range(7)}
                  | {4 ** j - 1 for j in range(1, 7)})
    return [(math.log10(n), run[n - 1]) for n in keep if 1 <= n <= N]


@figure("n16-bkh-opening", size=(FULL, 2.3), panels=2, share=True, aspect="auto", alt=ALT)
def opening(left, right):
    for c in (left, right):
        c.axes(0, 4.2, 0, 1, xlabel="N", ylabel="", xticks=[0, 1, 2, 3, 4],
               xticklabels=["1", "10", "10^2", "10^3", "10^4"], yticks=[1 / 3, 1 / 2, 2 / 3, 1],
               yticklabels=[r"\tfrac13", r"\tfrac12", r"\tfrac23", "1"], over=0.0)
        for y in (1 / 3, 1 / 2, 2 / 3):
            c.segment((0, y), (4, y), color="light", width=0.4)
    left.polyline(thin(THIRD), color="accent", width=1.0)
    left.polyline(thin(SEVENTH), color="ink", width=1.0)
    left.label((3, 0.5), r"\tfrac13", pos="above", gap=3)
    left.label((3, 1 / 3), r"\tfrac17", pos="below", gap=3)
    right.polyline(thin(ROOT), color="ink", width=1.0)
    right.polyline(thin(BLOCK), color="accent", width=1.0)
    # the label stands in a valley of the other curve, with a line to its own curve
    x63 = math.log10(63)
    right.segment((x63, 0.72), (x63, ROOT[62] + 0.015), color="ink", width=0.4)
    right.label((x63, 0.72), r"\sqrt2 - 1", pos="above", gap=2, size="footnotesize")
    right.text((3.3, 0.68), "the number with blocks", pos="above", size="scriptsize")
