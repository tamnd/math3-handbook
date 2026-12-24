"""A3, Chapter 4, fig:act-cauchy-tuples. The turn of a 5-tuple with product e, in McKay's proof of Cauchy's theorem.

If a1 a2 a3 a4 a5 = e, then a2 a3 a4 a5 a1 = a1^{-1} (a1 a2 a3 a4 a5) a1 = e. The program checks this in S3 for all
tuples with product e (6^4 = 1296 of them), and that the tuples fixed by the turn are the constant ones (a, ..., a)
with a^5 = e, here only (e, ..., e), since 5 does not divide 6.
"""

import itertools
import math

from mhb.figlib import FULL, figure

S3 = list(itertools.permutations(range(3)))
E = (0, 1, 2)


def mul(p, q):
    return tuple(p[q[i]] for i in range(3))


def prod(t):
    r = E
    for x in t:
        r = mul(r, x)
    return r


X = [t + (next(z for z in S3 if prod(t + (z,)) == E),) for t in itertools.product(S3, repeat=4)]
assert len(X) == 6 ** 4
for t in X:
    assert prod(t) == E and prod(t[1:] + t[:1]) == E
FIXED = [t for t in X if t[1:] + t[:1] == t]
assert FIXED == [(E,) * 5]

ALT = ("Two pentagons of five slots. The left one holds a1, a2, a3, a4, a5 in order round the pentagon, with the "
       "product a1 a2 a3 a4 a5 = e written under it. A straight arrow labelled turn leads to the right one, which "
       "holds a2, a3, a4, a5, a1 in the same slots, with a2 a3 a4 a5 a1 = e under it.")


def ring(c, cx, names):
    for i, nm in enumerate(names):
        a = math.pi / 2 - 2 * math.pi * i / 5
        p = (cx + 0.75 * math.cos(a), 0.75 * math.sin(a))
        c.circle(p, 0.24, color="accent", width=0.7)
        c.label(p, nm, pos="center", size="footnotesize")
    for i in range(5):
        a0 = math.pi / 2 - 2 * math.pi * i / 5 - 0.35
        a1 = a0 - 2 * math.pi / 5 + 0.7
        c.arc((cx, 0), 0.75, math.degrees(a1), math.degrees(a0), color="muted", width=0.5)


@figure("a3-act-cauchy-tuples", size=(FULL * 0.85, 1.8), alt=ALT)
def tuples(c):
    ring(c, 0, ["a_1", "a_2", "a_3", "a_4", "a_5"])
    ring(c, 3.6, ["a_2", "a_3", "a_4", "a_5", "a_1"])
    c.arrow((1.2, 0.2), (2.4, 0.2), color="ink", width=0.8)
    c.text((1.8, 0.3), "turn", pos="above", size="scriptsize")
    c.label((0, -1.15), "a_1 a_2 a_3 a_4 a_5 = e", pos="below", size="footnotesize")
    c.label((3.6, -1.15), "a_2 a_3 a_4 a_5 a_1 = e", pos="below", size="footnotesize")
