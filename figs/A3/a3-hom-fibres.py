"""A3, Chapter 3, fig:hom-fibres. The fibres of the reduction Z/12 -> Z/4.

The map sends a to a mod 4. It is a homomorphism, since (a + b) mod 4 depends only on a mod 4 and b mod 4, as 4
divides 12. The program checks this, and that each fibre has three elements and is a coset of the kernel {0, 4, 8}.
"""

from mhb.figlib import WIDE, figure

phi = {a: a % 4 for a in range(12)}
for a in range(12):
    for b in range(12):
        assert phi[(a + b) % 12] == (phi[a] + phi[b]) % 4
KER = [a for a in range(12) if phi[a] == 0]
assert KER == [0, 4, 8]
FIB = {k: [a for a in range(12) if phi[a] == k] for k in range(4)}
for k in range(4):
    assert FIB[k] == [(k + x) % 12 for x in KER]
COLS = ["series1", "series2", "series3", "series4"]

ALT = ("Twelve dots in four columns of three, labelled 0 4 8, 1 5 9, 2 6 10 and 3 7 11, each column in its own "
       "colour and boxed. Below them, four dots labelled 0 1 2 3 in the same colours, with an arrow from each column "
       "down to its dot. The first column, 0 4 8, is the kernel.")


@figure("a3-hom-fibres", size=(WIDE, 2.3), alt=ALT)
def fibres(c):
    for k in range(4):
        x = 1.3 * k
        c.rounded_rect(x - 0.38, 0.95, x + 0.38, 3.25, 0.15, color=COLS[k], width=0.9)
        for i, a in enumerate(FIB[k]):
            p = (x, 2.9 - 0.75 * i)
            c.point(p, color=COLS[k], r=2.4)
            c.label(p, str(a), pos="right", size="footnotesize", gap=3)
        c.arrow((x, 0.85), (x, 0.2), color="muted", width=0.8)
        c.point((x, 0), color=COLS[k], r=2.8)
        c.label((x, 0), str(k), pos="below", size="footnotesize", gap=3)
    c.text((-0.6, 2.1), r"$\mathbb{Z}/12$", pos="left", size="footnotesize")
    c.text((-0.6, 0.0), r"$\mathbb{Z}/4$", pos="left", size="footnotesize")
    c.text((0, 3.25), r"kernel", pos="above", size="scriptsize", color="series1")
