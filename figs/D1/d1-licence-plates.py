"""D1, Chapter 1, fig:licence-plates. Plates of three letters and three digits, with the options for each place.

Each panel draws a plate as six boxes with a sample plate in them, and under each box the number of options for that
place. In (a) letters may repeat, so the options are 26, 26, 26, 10, 10, 10. In (b) the letters differ, so the
options are 26, 25, 24, 10, 10, 10: the number of options for a place does not depend on the letters chosen before.
The method: the program counts the plates of (b) by brute force over all triples of letters, and checks both
products, 17,576,000 and 15,600,000.
"""

import os
import string
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from _d1 import cell  # noqa: E402

from mhb.figlib import FULL, figure, tint  # noqa: E402

LETTERS = string.ascii_uppercase
OPT_A = [26, 26, 26, 10, 10, 10]
OPT_B = [26, 25, 24, 10, 10, 10]
TRIPLES = sum(1 for t in product(LETTERS, repeat=3) if len(set(t)) == 3)
assert TRIPLES == 26 * 25 * 24


def prod(xs):
    out = 1
    for x in xs:
        out *= x
    return out


assert prod(OPT_A) == 26 ** 3 * 10 ** 3 == 17_576_000
assert prod(OPT_B) == TRIPLES * 1000 == 15_600_000

ALT = ("Two panels, each a licence plate of six boxes. (a) The plate K X K 0 4 7, with the numbers 26, 26, 26, 10, "
       "10, 10 under the boxes and the product 17,576,000. (b) The plate K X Q 0 4 7, with the numbers 26, 25, 24, "
       "10, 10, 10 under the boxes and the product 15,600,000.")

S = 0.36            # the side of a box
GAP = 0.06


def plate(c, chars, opts, total):
    xs = [k * (S + GAP) + (0.14 if k >= 3 else 0.0) for k in range(6)]
    c.rounded_rect(-0.1, -0.1, xs[-1] + S + 0.1, S + 0.1, 0.08, color="ink", width=0.8, fill=tint("muted", 0.92))
    for k, (x, ch, n) in enumerate(zip(xs, chars, opts)):
        cell(c, x, 0.0, S, False, text=r"\mathrm{" + ch + "}")
        c.label((x + S / 2, -0.12), str(n), pos="below", color="accent" if k < 3 else "ink", size="footnotesize")
    c.label(((xs[0] + xs[-1] + S) / 2, -0.5), total, pos="below", size="footnotesize")


@figure("d1-licence-plates", size=(FULL, 1.35), panels=2, alt=ALT)
def plates(a, b):
    plate(a, "KXK047", OPT_A, r"26^3 \cdot 10^3 = 17{,}576{,}000")
    a.caption = "letters may repeat"
    plate(b, "KXQ047", OPT_B, r"26 \cdot 25 \cdot 24 \cdot 10^3 = 15{,}600{,}000")
    b.caption = "three different letters"
