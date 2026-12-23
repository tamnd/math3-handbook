"""T5, Chapter 6, fig:lunr-residue. The unramified extensions K_d of K and the fields F_(q^d), for the divisors d of 12.

The program computes the divisors and the covering relations.
"""

from mhb.figlib import FULL, figure

DIV = [d for d in range(1, 13) if 12 % d == 0]
COVER = [(a, b) for a in DIV for b in DIV
         if a < b and b % a == 0 and not any(a < m < b and m % a == 0 and b % m == 0 for m in DIV)]
assert DIV == [1, 2, 3, 4, 6, 12]
assert COVER == [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)]
POS = {1: (1.0, 0.0), 2: (0.0, 1.0), 3: (2.0, 1.0), 4: (-1.0, 2.0), 6: (1.0, 2.0), 12: (0.0, 3.0)}
SHIFT = 5.6

ALT = ("Two equal diagrams of the divisors 1, 2, 3, 4, 6, 12 of 12. Left, the fields K, K_2, K_3, K_4, K_6 and "
       "K_12. Right, the fields F_q, F_q^2, F_q^3, F_q^4, F_q^6 and F_q^12. Lines join a field with the next "
       "larger ones. An arrow with the words residue field leads from the left diagram to the right one.")


@figure("t5-lunr-residue", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.7, SHIFT + 2.7, -0.35, 3.35)
    for s in (0.0, SHIFT):
        for a, b in COVER:
            (x0, y0), (x1, y1) = POS[a], POS[b]
            t = 0.27
            c.segment((s + x0 + t * (x1 - x0), y0 + t * (y1 - y0)), (s + x1 - t * (x1 - x0), y1 - t * (y1 - y0)),
                      color="muted", width=0.8)
    for d in DIV:
        x, y = POS[d]
        c.label((x, y), "K" if d == 1 else f"K_{{{d}}}", pos="center", size="small", gap=0)
        c.label((SHIFT + x, y), r"\mathbb{F}_q" if d == 1 else rf"\mathbb{{F}}_{{q^{{{d}}}}}", pos="center", size="small",
                gap=0)
    c.arrow((2.55, 1.5), (4.25, 1.5), color="accent", width=1.1)
    c.text((3.4, 1.72), "residue field", size="footnotesize", color="accent", gap=0)
