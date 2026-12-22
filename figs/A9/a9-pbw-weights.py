"""A9, Chapter 10, fig:pbw-weights. The 20 monomials f^a h^b e^c of degree at most 3, by the weight 2(c - a).

The program checks the numbers 1, 2, 4, 6, 4, 2, 1 of monomials in the columns.
"""

from mhb.figlib import FULL, figure, tint


def tex(a, b, d):
    s = "".join(x + (f"^{n}" if n > 1 else "") for x, n in (("f", a), ("h", b), ("e", d)) if n)
    return s or "1"


COL = {w: [] for w in range(-6, 7, 2)}
for n in range(4):
    for a in range(n + 1):
        for d in range(n - a + 1):
            COL[2 * (d - a)].append(tex(a, n - a - d, d))
assert [len(COL[w]) for w in sorted(COL)] == [1, 2, 4, 6, 4, 2, 1]
assert set(COL[0]) == {"1", "h", "h^2", "h^3", "fe", "fhe"}

ALT = ("Seven columns for the weights -6, -4, -2, 0, 2, 4, 6. They hold 1, 2, 4, 6, 4, 2 and 1 monomials. The shaded "
       "column of weight 0 holds 1, h, h^2, fe, h^3 and fhe.")


@figure("a9-pbw-weights", size=(FULL, 2.3), alt=ALT)
def weights(c):
    s, t = 0.7, 0.28
    c.rounded_rect(-0.29, 0.05, 0.29, 6 * t + 0.1, 0.05, fill=tint("accent", 0.85))
    for w, names in COL.items():
        x = w / 2 * s
        for i, m in enumerate(names):
            c.label((x, (i + 0.5) * t + 0.08), m, pos="center", size="footnotesize")
        c.segment((x, -0.03), (x, 0.03), color="ink", width=0.6)
        c.label((x, -0.04), str(w), pos="below", size="footnotesize")
    c.segment((-3.5 * s, 0), (3.5 * s, 0), color="ink", width=0.6)
    c.text((0, -0.36), r"weight $2(c - a)$", size="footnotesize", color="muted")
