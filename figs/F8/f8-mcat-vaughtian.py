"""F8, Chapter 11, fig:mcat-vaughtian. A Vaughtian pair: two classes, and the general picture.

A finite model of the left panel: two classes of points. The program checks that the transposition of the new point c
with an old point of its class keeps the relation E, and that the class C_0 is the same with and without c.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

C0, C1 = [("C0", k) for k in range(5)], [("C1", k) for k in range(5)]
new = ("C1", "c")
M, N = C0 + C1, C0 + C1 + [new]
E = lambda u, v: u[0] == v[0]
for old in C1:
    swap = {old: new, new: old}
    s = lambda p: swap.get(p, p)
    assert all(E(u, v) == E(s(u), s(v)) for u, v in product(N, repeat=2))
a = C0[0]
assert [u for u in N if E(u, a)] == [u for u in M if E(u, a)] == C0

ALT = ("Left: a box for the model M with two columns of five points, the classes C_0 and C_1. The larger box N "
       "also contains one hollow point c. It lies in the box of the class C_1, below the five old points, and "
       "this box extends out of M. The class C_0 is colored. Right: a box N with the box M inside it, and inside "
       "M a colored region with the name phi(M) = phi(N). The part of N outside M is empty of the colored "
       "region, and it has the label: new elements.")


@figure("f8-mcat-vaughtian", size=(FULL * 0.95, 2.5), alt=ALT)
def vaughtian(c):
    c.rounded_rect(-0.3, -1.6, 5.7, 4.3, 0.15, width=0.8)
    c.rounded_rect(0, -0.1, 5.4, 4.0, 0.15, color="muted", width=0.7)
    c.rounded_rect(0.35, 0.15, 2.35, 3.0, 0.12, color="accent", width=0.8, fill=tint("accent", 0.85))
    c.rounded_rect(3.05, -1.3, 5.05, 3.0, 0.12, color="muted", width=0.6)
    for k in range(5):
        c.point((1.35, 0.5 + 0.5 * k), r=2.2, color="accent")
        c.point((4.05, 0.5 + 0.5 * k), r=2.2)
    c.point((4.05, -0.75), r=2.4, hollow=True)
    c.label((4.05, -0.75), "c", pos="right", size="footnotesize", gap=4)
    c.label((1.35, 3.0), "C_0", pos="above", size="footnotesize", gap=2, color="accent")
    c.label((4.05, 3.0), "C_1", pos="above", size="footnotesize", gap=2)
    c.label((2.7, 3.55), r"\mathfrak{M}", pos="center", size="footnotesize", color="muted")
    c.label((0.6, -0.85), r"\mathfrak{N}", pos="center", size="footnotesize")
    x = 7.4
    c.rounded_rect(x, -1.6, x + 6.4, 4.3, 0.15, width=0.8)
    c.rounded_rect(x + 0.3, -0.1, x + 4.7, 4.0, 0.15, color="muted", width=0.7)
    c.rounded_rect(x + 0.7, 0.5, x + 4.3, 2.7, 0.3, color="accent", width=0.8, fill=tint("accent", 0.85))
    c.label((x + 2.5, 1.6), r"\varphi(\mathfrak{M}) = \varphi(\mathfrak{N})", pos="center", size="footnotesize",
            color="accent")
    c.label((x + 2.5, 3.4), r"\mathfrak{M}", pos="center", size="footnotesize", color="muted")
    c.label((x + 5.5, 3.4), r"\mathfrak{N}", pos="center", size="footnotesize")
    c.text((x + 3.2, -0.85), "new elements", pos="center", size="footnotesize")
