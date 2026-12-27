"""C9, Chapter 10, fig:latw-lwe. LWE samples in dimension 1 against uniform pairs.

300 samples (a, b) with a uniform in Z_97, s = 3 and b = 3a + e mod 97, where e is a normal number of standard
deviation 3 rounded to an integer (seed 97); and 300 uniform pairs (seed 98). The program asserts that every LWE
sample has |b - 3a mod 97| <= 12 (centred residue), and that fewer than a third of the uniform pairs do.
"""

import random

from mhb.figlib import figure, style

Q, S = 97, 3


def centred(x):
    x %= Q
    return x - Q if x > Q // 2 else x


rng = random.Random(97)
LWE = []
for _ in range(300):
    a = rng.randrange(Q)
    LWE.append((a, (S * a + round(rng.gauss(0, 3))) % Q))
rng = random.Random(98)
UNI = [(rng.randrange(Q), rng.randrange(Q)) for _ in range(300)]
assert all(abs(centred(b - S * a)) <= 12 for a, b in LWE)
assert sum(abs(centred(b - S * a)) <= 12 for a, b in UNI) < 100

ALT = ("Two square panels with axes a and b from 0 to 96. Left: 300 dots in three slanted bands of slope 3, close to "
       "three grey lines. Right: 300 dots spread evenly over the square.")


@figure("c9-latw-lwe", size=(4.6, 2.45), panels=2, aspect="equal", alt=ALT)
def lwe(left, right):
    for c, pts in ((left, LWE), (right, UNI)):
        c.axes(0, 97, 0, 97, xlabel="a", ylabel="b", xticks=(0, 48, 96), yticks=(48, 96), over=6)
        c.view(-14, 110, -14, 110)
        c.scatter(pts, color="ink" if c is right else "accent", r=1.3)
    for k in range(3):
        left.segment((97 * k / 3, 0), (97 * (k + 1) / 3, 97), color="muted", width=style.CONSTR)
    left.caption = "LWE, s = 3"
    right.caption = "uniform"
