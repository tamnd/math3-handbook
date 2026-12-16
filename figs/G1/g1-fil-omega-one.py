"""G1, Chapter 8, fig:fil-omega-one. No sequence of countable ordinals converges to omega_1.

A schematic line of the space [0, omega_1]: the drawn place of an ordinal grows with the ordinal, the marks 0, omega,
omega 2 and omega^2 are labelled, and omega_1 is a filled point at the far right, since it belongs to the space. The
terms alpha_n of a sequence of countable ordinals are drawn as dots; they have a bound gamma < omega_1 (by
thm:cof-successor-regular and lem:cof-bounded). The neighbourhood (gamma, omega_1] of omega_1 is drawn thick in the
accent colour. The program checks that every term is at most gamma, so that no term lies in the neighbourhood, and
that the neighbourhood is drawn after gamma and ends at omega_1.
"""

from mhb.figlib import FULL, figure

G, W1 = 6.2, 9.0
MARKS = [(0.0, "0"), (2.0, r"\omega"), (3.4, r"\omega 2"), (4.8, r"\omega^2")]
SEQ = [0.8, 2.6, 1.5, 3.9, 4.4, 5.3, 2.2, 5.8, 4.1, 6.0]
assert all(a <= G for a in SEQ)
NB = (G, W1)
assert NB[0] == G and NB[1] == W1 and not any(NB[0] < a <= NB[1] for a in SEQ)
ALT = ("A horizontal line of ordinals. From the left, marks for 0, omega, omega times 2 and omega squared. Dots of a "
       "sequence lie between 0 and a point gamma. From gamma to the filled point omega one at the far right, the line "
       "is thick and coloured: this neighbourhood of omega one holds no dot of the sequence. Part of it is dashed to "
       "show that the line is not to scale.")


@figure("g1-fil-omega-one", size=(FULL * 0.9, 1.0), alt=ALT)
def omega_one(c):
    c.view(-0.4, W1 + 0.4, -0.7, 0.55)
    c.segment((0, 0), (G, 0), color="ink", width=0.8)
    c.segment((G, 0), (7.4, 0), color="accent", width=2.6)
    c.segment((7.4, 0), (W1, 0), color="accent", width=2.6, dash="dashed")
    for x, t in MARKS:
        c.segment((x, -0.08), (x, 0.08), color="ink", width=0.6)
        c.label((x, 0), t, pos="below", size="scriptsize", gap=5)
    for x in SEQ:
        c.point((x, 0.2), r=1.2)
    c.label((2.9, 0.2), r"\alpha_n", pos="above", size="scriptsize", gap=4)
    c.point((G, 0), r=1.8, hollow=True, color="accent")
    c.label((G, 0), r"\gamma", pos="below", size="scriptsize", gap=5)
    c.label((7.9, 0), r"(\gamma, \omega_1]", pos="above", size="scriptsize", color="accent", gap=5)
    c.point((W1, 0), r=2.0)
    c.label((W1, 0), r"\omega_1", pos="below", size="scriptsize", gap=5)
