"""F8 Chapter 8, fig:omty-never-two. The three models of the proof that no complete theory has exactly two
countable models.

Three boxes stand in a row: the prime model M, the model K that is prime over a realization a of p, and the
saturated model N. Arrows M -> K -> N are elementary embeddings: M is prime, and N is saturated, so each countable
model embeds into it. The program checks the table of the realized types: M realizes neither p nor q, K realizes p
and not q, N realizes both, so the three rows of the table differ and the three models are not isomorphic.
"""

from mhb.figlib import FULL, figure, tint

MODELS = ["M", "K", "N"]
REALIZES = {"M": (False, False), "K": (True, False), "N": (True, True)}
BOX = [(0.0, 0.0, 2.2, 1.2), (3.2, 0.0, 5.4, 1.2), (6.4, 0.0, 8.6, 1.2)]
NOTE = {"M": ("prime", r"\text{omits } p"), "K": ("prime over a", r"\text{omits } q"),
        "N": ("saturated", r"\text{realizes } p, q")}

assert len(set(REALIZES.values())) == 3
assert all(a[2] < b[0] for a, b in zip(BOX, BOX[1:]))

ALT = ("Three boxes in a row joined by arrows from left to right. The left box is the prime model M, which omits "
       "the type p. The middle box is the model K, prime over a tuple a that realizes p; it omits a type q over a. "
       "The right box is the saturated model N, which realizes p and q.")


@figure("f8-omty-never-two", size=(FULL * 0.85, 1.25), alt=ALT)
def never_two(c):
    for m, b in zip(MODELS, BOX):
        sat = m == "N"
        c.rounded_rect(*b, 0.15, fill=tint("accent", 0.85 if sat else 0.93), color="muted", width=0.6)
        cx = (b[0] + b[2]) / 2
        c.label((cx, 0.9), rf"\mathfrak{{{m}}}", pos="center", size="footnotesize")
        c.text((cx, 0.6), NOTE[m][0], pos="center", size="scriptsize")
        c.label((cx, 0.3), NOTE[m][1], pos="center", size="scriptsize")
    for a, b in zip(BOX, BOX[1:]):
        c.arrow((a[2] + 0.1, 0.6), (b[0] - 0.1, 0.6), color="ink", width=0.6)
        c.label(((a[2] + b[0]) / 2, 0.6), r"\preccurlyeq", pos="above", size="scriptsize", gap=2)
