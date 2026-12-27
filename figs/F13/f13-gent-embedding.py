"""F13, Chapter 4, fig:gent-embedding. The rule for a universal formula in the finite and in the infinite calculus.
"""

from mhb.figlib import FULL, figure, tint

M = 4
COPIES = 4
UNIT = 0.35

HI = 1.45
ALT = ("Left: a triangle, the derivation of Gamma, A(y) with the height 4, then a bar with the sign for all, and Gamma, for "
       "all x A(x) below it. An arrow with the words y = 0, 1, 2 and so on goes to the right. Right: four triangles of the "
       "same height for Gamma, A(0), Gamma, A(1), Gamma, A(2) and Gamma, A(3), then dots, over one long bar for the "
       "omega-rule, and Gamma, for all x A(x) below it. Both conclusions have the height 5.")


@figure("f13-gent-embedding", size=(FULL, HI), alt=ALT)
def embedding(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 1.35

    def piece(x, name):
        c.label((x, y), r"\Gamma, \ " + name, pos="center", size="small")
        b = y + 0.33
        c.polygon([(x, b), (x - 0.55, b + M * UNIT), (x + 0.55, b + M * UNIT)], fill=tint("accent", 0.65), color="muted",
                  width=0.6)
        c.label((x, b + 0.68 * M * UNIT), str(M), pos="center", size="footnotesize")

    def below(x0, x1, sign, text):
        c.segment((x0, y - 0.36), (x1, y - 0.36), width=0.8)
        if text:
            c.text((x1 + 0.1, y - 0.36), sign, pos="right", size="footnotesize", color="accent", gap=0)
        else:
            c.label((x1 + 0.1, y - 0.36), sign, pos="right", size="footnotesize", color="accent", gap=0)
        m = (x0 + x1) / 2
        c.label((m, y - 0.76), r"\Gamma, \ \forall x \, A(x)", pos="center", size="small")
        c.label((m, y - 1.18), r"\text{height } %d" % (M + 1), pos="center", size="footnotesize", color="muted")

    piece(1.2, "A(y)")
    below(0.3, 2.1, r"\forall", False)
    c.arrow((2.75, y + 0.75), (4.55, y + 0.75), width=0.8)
    c.label((3.65, y + 1.05), r"y = 0, 1, 2, \dots", pos="center", size="footnotesize")
    a, d = 5.85, 1.6
    for n in range(COPIES):
        piece(a + n * d, "A(%d)" % n)
    c.label((a + (COPIES - 0.4) * d, y), r"\cdots", pos="center", size="small")
    below(a - 0.8, a + (COPIES - 0.15) * d, "ω-rule", True)
