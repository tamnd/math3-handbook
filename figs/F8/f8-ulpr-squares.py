"""F8, Chapter 3, fig:ulpr-squares. The primes below 60 and the question if -1 is a square modulo p.

The program tests by a search if -1 is a square modulo p, and checks that this holds exactly for p = 2 and for the
primes of the form 4k + 1.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 60) if all(p % d for d in range(2, p))]
SQUARE = {p: any((x * x + 1) % p == 0 for x in range(p)) for p in PRIMES}
assert len(PRIMES) == 17
assert all(SQUARE[p] == (p == 2 or p % 4 == 1) for p in PRIMES)

FILLED = [p for p in PRIMES if SQUARE[p]]
HOLLOW = [p for p in PRIMES if not SQUARE[p]]
assert FILLED == [2, 5, 13, 17, 29, 37, 41, 53] and HOLLOW == [3, 7, 11, 19, 23, 31, 43, 47, 59]

ALT = ("The 17 primes below 60 in a row of boxes, in order. Filled boxes, set a little higher: 2, 5, 13, 17, 29, 37, "
       "41, 53. Hollow boxes, set lower: 3, 7, 11, 19, 23, 31, 43, 47, 59. Dots follow in both rows.")


@figure("f8-ulpr-squares", size=(FULL * 0.9, 0.95), alt=ALT)
def squares(c):
    w, h, gap = 0.62, 0.56, 0.9
    for k, p in enumerate(PRIMES):
        x, y = k * w, gap if SQUARE[p] else 0.0
        c.rounded_rect(x - w / 2 + 0.03, y - h / 2, x + w / 2 - 0.03, y + h / 2, 0.06, width=0.7,
                       color="accent" if SQUARE[p] else "ink", fill=tint("accent", 0.75) if SQUARE[p] else None)
        c.label((x, y), str(p), pos="center", size="footnotesize")
    for y in (0.0, gap):
        c.label((len(PRIMES) * w, y), r"\cdots", pos="center", size="footnotesize", color="muted")
