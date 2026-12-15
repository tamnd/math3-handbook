"""S12, Chapter 8, fig:irr-pairs. Cards for the prime factors: (a) 36 = 2 2 3 3, with each pair of equal primes in
one frame, so 36 is the square of 2 * 3 = 6; (b) 40 = 2 2 2 5, with one pair of 2s in a frame and a 2 and a 5 left
with no partner, in dashed frames.

Method: factors and is_square of the kit give the primes and decide the squares. The code pairs equal neighbours
in the sorted list and checks that 36 leaves no card and 40 leaves the cards 2 and 5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import LIGHT, MID, factors, is_square  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402


def pair_up(fs):
    pairs, single, i = [], [], 0
    while i < len(fs):
        if i + 1 < len(fs) and fs[i] == fs[i + 1]:
            pairs.append(fs[i])
            i += 2
        else:
            single.append(fs[i])
            i += 1
    return pairs, single


assert factors(36) == [2, 2, 3, 3] and pair_up(factors(36)) == ([2, 3], []) and is_square(36)
assert factors(40) == [2, 2, 2, 5] and pair_up(factors(40)) == ([2], [2, 5]) and not is_square(40)
S = 0.8


def card(c, x, v):
    c.rounded_rect(x, 0, x + S, S * 1.25, 0.1, fill=LIGHT, color="ink", width=0.6)
    c.label((x + S / 2, S * 0.625), str(v), pos="center")


def draw(c, n):
    pairs, single = pair_up(factors(n))
    x = 0.0
    for v in pairs:
        c.rounded_rect(x - 0.12, -0.15, x + 2 * S + 0.32, S * 1.25 + 0.15, 0.18, color="accent", width=0.9,
                       fill=MID)
        card(c, x, v)
        card(c, x + S + 0.2, v)
        x += 2 * S + 0.7
    for v in single:
        c.rounded_rect(x - 0.12, -0.15, x + S + 0.12, S * 1.25 + 0.15, 0.18, color="muted", width=0.7,
                       dash="dashed")
        card(c, x, v)
        x += S + 0.5
    c.label((-0.3, S * 0.625), f"{n} =", pos="left")


@figure("s12-irr-pairs", size=(WIDE, 0.9), panels=2, alt="Left: 36 as four cards 2, 2, 3, 3, framed in two pairs of equal primes. Right: 40 as four cards 2, 2, 2, 5; one pair of 2s is framed, and a 2 and a 5 stand alone in dashed frames.")
def pairs(a, b):
    draw(a, 36)
    a.caption = "a square"
    draw(b, 40)
    b.caption = "not a square"
