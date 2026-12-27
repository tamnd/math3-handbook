"""F8, Chapter 11, fig:mcat-two-cardinal. The chain of omega_1 models with one fixed countable set.

The example behind the picture: M_alpha has the class C_0 = phi and the class C_1 = omega (1 + alpha), an ordinal.
The program checks for the ordinals below omega 5, written as pairs (a, b) for omega a + b, that the second class
grows at each step and that at the limit omega it is the union of the earlier ones.
"""

from mhb.figlib import FULL, figure, tint

size = lambda n: (1 + n, 0)                          # the class C_1 of M_n is the ordinal omega (1 + n) = (1 + n, 0)
points = [(a, b) for a in range(5) for b in range(30)]
below = lambda n: {p for p in points if p < size(n)}
for n in range(4):
    assert below(n) < below(n + 1) and (1 + n, 0) in below(n + 1) - below(n)
assert set().union(*(below(n) for n in range(5))) == set(points)

ALT = ("A horizontal colored band with the label phi(M_0) = phi(M_alpha) = phi(K) runs through the whole "
       "picture. On it stand boxes of growing height from left to right: M_0, M_1, M_2, dots, M_omega, "
       "M_(omega+1), dots, and the union K at the right end. Between M_0 and M_1, between M_1 and M_2, and "
       "between M_omega and M_(omega+1) stands the sign for an elementary substructure. Below the boxes: all are "
       "isomorphic to M_0, for each alpha below omega_1. Below the last box: size aleph_1.")


@figure("f8-mcat-two-cardinal", size=(FULL * 0.95, 2.6), alt=ALT)
def chain(c):
    boxes = [(0.0, 1.5, r"\mathfrak{M}_0"), (2.0, 1.9, r"\mathfrak{M}_1"), (4.0, 2.3, r"\mathfrak{M}_2"),
             (7.2, 3.0, r"\mathfrak{M}_\omega"), (9.2, 3.4, r"\mathfrak{M}_{\omega+1}"), (12.6, 4.4, r"\mathfrak{K}")]
    w = 1.6
    for x, h, name in boxes:
        c.rounded_rect(x, 0, x + w, h, 0.1, width=0.8)
        c.label((x + w / 2, h), name, pos="above", size="footnotesize", gap=2)
    c.rounded_rect(-0.25, 0.25, 14.45, 0.95, 0.12, color="accent", width=0.8, fill=tint("accent", 0.85))
    c.label((7.1, 0.6), r"\varphi(\mathfrak{M}_0) = \varphi(\mathfrak{M}_\alpha) = \varphi(\mathfrak{K})", pos="center",
            size="footnotesize", color="accent")
    for x in (1.8, 3.8, 9.0):
        c.label((x, 1.25), r"\preccurlyeq", pos="center", size="scriptsize")
    for x in (6.4, 11.7):
        c.label((x, 1.6), r"\cdots", pos="center", size="footnotesize")
    c.brace((10.8, -0.15), (0, -0.15), label=r"$\mathfrak{M}_\alpha \cong \mathfrak{M}_0$ for each $\alpha < \omega_1$",
            math=False, size="footnotesize")
    c.label((13.4, -0.35), r"\text{size } \aleph_1", pos="below", size="footnotesize", gap=2)
