"""G1, Chapter 5, fig:tcpt-omega-one. A sequence of countable ordinals has a subsequence that converges below omega_1.

A schematic line of the ordinals below omega_1: the drawn place of an ordinal grows with the ordinal, the marks 0,
omega, omega 2 and omega^2 are labelled, and omega_1 is a hollow point at the far right, after a dashed gap. The
sequence alpha_n is drawn in the accent colour; its terms with even index increase to gamma = G, the supremum of the
sequence, and the program checks that they increase, that each term is at most G, and that all but finitely many even
terms lie in each interval (delta, G] with delta < G, here for the drawn delta and for a few more.
"""

from mhb.figlib import FULL, figure

G, D, W1 = 6.5, 5.7, 9.0
MARKS = [(0.0, "0"), (2.0, r"\omega"), (3.4, r"\omega 2"), (4.8, r"\omega^2")]
ODD = [1.0, 3.0, 2.5, 4.2, 1.6, 3.9]
SEQ = []
for k, o in enumerate(ODD):
    SEQ += [o, G - 1.6 / 2 ** k]
EVEN = SEQ[1::2]
assert all(a < b for a, b in zip(EVEN, EVEN[1:])) and max(SEQ) <= G
for d in (D, 6.0, 6.3, 6.4):
    assert any(all(d < e <= G for e in EVEN[m:]) for m in range(len(EVEN)))
ALT = ("A horizontal line of ordinals. From the left, marks for 0, omega, omega times 2 and omega squared, then a "
       "point gamma, then a dashed stretch and a hollow point omega one at the far right. The twelve dots of a "
       "sequence lie between 0 and gamma. Six of them are grey and stand on the line. The other six, a subsequence, "
       "are coloured, stand just above the line and crowd up to gamma from the left. A thick short interval goes "
       "from a hollow dot delta to gamma, and the last four coloured dots stand over it.")


@figure("g1-tcpt-omega-one", size=(FULL * 0.95, 1.1), alt=ALT)
def omega_one(c):
    c.view(-0.4, W1 + 0.4, -0.75, 0.6)
    c.segment((0, 0), (7.4, 0), color="ink", width=0.8)
    c.segment((7.4, 0), (W1, 0), color="ink", width=0.8, dash="dashed")
    for x, t in MARKS:
        c.segment((x, -0.08), (x, 0.08), color="ink", width=0.6)
        c.label((x, 0), t, pos="below", size="scriptsize", gap=5)
    c.segment((D, 0), (G, 0), color="accent", width=2.4)
    c.point((D, 0), r=1.6, hollow=True, color="accent")
    c.label((D, 0), r"\delta", pos="below", size="scriptsize", color="accent", gap=4)
    for k, x in enumerate(SEQ):
        c.point((x, 0.18 if k % 2 else 0.0), r=1.2, color="accent" if k % 2 else "muted")
    c.point((G, 0), r=1.8)
    c.label((G, 0), r"\gamma", pos="below", size="scriptsize", gap=5)
    c.point((W1, 0), r=1.8, hollow=True)
    c.label((W1, 0), r"\omega_1", pos="below", size="scriptsize", gap=5)
