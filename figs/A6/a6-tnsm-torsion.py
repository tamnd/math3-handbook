"""A6, Chapter 5, fig:tnsm-torsion. Why Q (x) Z/n = 0, as a chain of equal tensors.

Top row, the case n = 3: 1/2 (x) 1 = (3 * 1/6) (x) 1 = 1/6 (x) 3 = 1/6 (x) 0 = 0 in Q (x) Z/3. Bottom row, the general
step for q in Q and t in a group with nt = 0: q (x) t = (n * q/n) (x) t = q/n (x) nt = q/n (x) 0 = 0. Under each
equals sign is the rule that it uses. The program checks the arithmetic of the top row with fractions and that each
row has the same four rules.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

n, q, t = 3, Fr(1, 2), 1
assert n * (q / n) == q and q / n == Fr(1, 6) and (n * t) % n == 0

TOP = [r"\tfrac12 \otimes 1", r"\bigl(3 \cdot \tfrac16\bigr) \otimes 1", r"\tfrac16 \otimes 3", r"\tfrac16 \otimes 0",
       "0"]
LOW = [r"q \otimes t", r"\bigl(n \cdot \tfrac{q}{n}\bigr) \otimes t", r"\tfrac{q}{n} \otimes nt",
       r"\tfrac{q}{n} \otimes 0", "0"]
WHY = [r"q = n \cdot \tfrac{q}{n}", r"\text{move } n", r"nt = 0", r"x \otimes 0 = 0"]
assert len(TOP) == len(LOW) == len(WHY) + 1

ALT = ("Two rows of tensors joined by equals signs. Top row, in Q tensor Z mod 3: one half tensor 1 equals (3 times one "
       "sixth) tensor 1, equals one sixth tensor 3, equals one sixth tensor 0, equals 0. The last 0 is in the accent "
       "colour. Bottom row, in grey, the general case: q tensor t equals (n times q over n) tensor t, equals q over "
       "n tensor nt, equals q over n tensor 0, equals 0. Under each equals sign of the bottom row is its reason: "
       "q equals n times q over n; move n across; nt equals 0; a tensor with 0 is 0.")

X = [0.0, 2.2, 4.4, 6.4, 8.0]


@figure("a6-tnsm-torsion", size=(FULL, 1.3), alt=ALT)
def torsion(c):
    for k, (top, low) in enumerate(zip(TOP, LOW)):
        last = k == len(TOP) - 1
        c.label((X[k], 1.0), top, pos="center", gap=0, color="accent" if last else "ink")
        c.label((X[k], 0.0), low, pos="center", gap=0, color="muted")
    for k, why in enumerate(WHY):
        xm = (X[k] + X[k + 1]) / 2 + (0.15 if k == 0 else 0.0)
        c.label((xm, 1.0), "=", pos="center", gap=0)
        c.label((xm, 0.0), "=", pos="center", gap=0, color="muted")
        c.label((xm, -0.55), why, pos="center", gap=0, size="scriptsize", color="muted")
    c.label((-1.0, 1.0), r"\mathbb{Q} \otimes \mathbb{Z}/3:", pos="left", size="footnotesize")
    c.label((-1.0, 0.0), r"\text{if } nt = 0:", pos="left", size="footnotesize", color="muted")
