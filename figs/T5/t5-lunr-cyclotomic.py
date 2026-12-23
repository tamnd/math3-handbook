"""T5, Chapter 6, fig:lunr-cyclotomic. Q_p(zeta_m) as a composite of a totally ramified and an unramified extension.

The program computes the degrees of the example p = 2, m = 12: phi(4) = 2 and the order of 2 modulo 3, which is 2.
"""

from math import gcd

from mhb.figlib import FULL, figure

P, N, M1 = 2, 2, 3
E = sum(gcd(a, P ** N) == 1 for a in range(P ** N))
F = next(f for f in range(1, M1) if (P ** f - 1) % M1 == 0)
assert (E, F, P ** N * M1) == (2, 2, 12)
NAMES = [[r"\mathbb{Q}_p", r"\mathbb{Q}_p(\zeta_{p^n})", r"\mathbb{Q}_p(\zeta_{m'})", r"\mathbb{Q}_p(\zeta_m)"],
         [r"\mathbb{Q}_2", r"\mathbb{Q}_2(\zeta_4)", r"\mathbb{Q}_2(\zeta_3)", r"\mathbb{Q}_2(\zeta_{12})"]]
AT = [(0.0, 0.0), (-1.5, 1.5), (1.5, 1.5), (0.0, 3.0)]
SHIFT = 5.9

ALT = ("Two diamonds of fields. Left, Q_p at the bottom, the field of the roots of unity of order p^n on the "
       "left, that of order m' on the right, and that of order m at the top. The sides up to the left have the "
       "label e and the sides up to the right have the label f. Right, the same for p = 2 and m = 12, with the "
       "fields of the roots of unity of order 4, 3 and 12, and all four sides have the degree 2.")


@figure("t5-lunr-cyclotomic", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, SHIFT + 2.6, -0.4, 3.4)
    for k, s in enumerate((0.0, SHIFT)):
        for a, b, ram in ((0, 1, True), (2, 3, True), (0, 2, False), (1, 3, False)):
            (x0, y0), (x1, y1) = AT[a], AT[b]
            t = 0.24
            c.segment((s + x0 + t * (x1 - x0), y0 + t * (y1 - y0)), (s + x1 - t * (x1 - x0), y1 - t * (y1 - y0)),
                      color="accent" if ram else "ink", width=1.3 if ram else 0.8)
            mid = (s + (x0 + x1) / 2, (y0 + y1) / 2)
            text = ("e" if ram else "f") + (f" = {E if ram else F}" if k else "")
            side = {(0, 1): "below left", (2, 3): "above right", (0, 2): "below right", (1, 3): "above left"}
            c.label(mid, text, pos=side[a, b],
                    size="footnotesize", color="accent" if ram else "ink")
        for (x, y), name in zip(AT, NAMES[k]):
            c.label((s + x, y), name, pos="center", size="small", gap=0)
