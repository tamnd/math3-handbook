"""T5, Chapter 3, fig:lhen-henselian. Three local rings with residue field F_7, one inside the other.

The program checks that 3 is a unit modulo 7, that x^2 - 2 has a simple root modulo 7 and no rational root, and that
x^2 + x + 7 has the simple root 0 modulo 7 and a negative discriminant, so the smallest ring is not henselian.
"""

from math import isqrt

from mhb.figlib import FULL, figure, tint

assert 3 % 7 and any((x * x - 2) % 7 == 0 and 2 * x % 7 for x in range(7)) and isqrt(2) ** 2 != 2
assert 7 % 7 == 0 and 1 % 7 and 1 - 4 * 7 < 0

ROWS = [(r"\mathbb{Z}_{(7)}", r"3x - 1", r"\xi = \tfrac13", "no", "no"),
        (r"A", r"x^2 - 2", r"\xi = \sqrt2", "yes", "no"),
        (r"\mathbb{Z}_7", r"x - \xi", r"\xi = \sum_n 7^{n!}", "yes", "yes")]

ALT = ("Three nested frames. The inner one is the localization of the integers at 7, with the root 1/3 of 3x - 1. "
       "It is not henselian and not complete. The middle one is the ring A, with a square root of 2. It is henselian "
       "and not complete. The outer one is the ring of 7-adic integers, with the sum of the powers 7^(n!). It is "
       "henselian and complete.")


@figure("t5-lhen-henselian", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.15, 12.2, -3.45, 1.15)
    for k in (2, 1, 0):
        d = 0.18 * (2 - k)
        c.rounded_rect(d, -1.05 * k - 0.95, 7.2 - d, 0.15 + 0.12 * k, 0.2, color="accent", width=0.9,
                       fill=tint("accent", 0.72 + 0.08 * k))
    for k, (ring, poly, root, hens, comp) in enumerate(ROWS):
        y = -1.05 * k - 0.45
        c.label((1.2, y), ring, pos="center", size="small")
        c.label((3.3, y), poly, pos="center", size="footnotesize")
        c.label((5.6, y), root, pos="center", size="footnotesize")
        for x, word in ((8.7, hens), (10.9, comp)):
            c.text((x, y), word, pos="center", size="footnotesize", color="ink" if word == "yes" else "muted")
    c.text((8.7, 0.7), "henselian", pos="center", size="footnotesize")
    c.text((10.9, 0.7), "complete", pos="center", size="footnotesize")
    c.segment((7.7, 0.35), (11.9, 0.35), color="muted", width=0.5)
