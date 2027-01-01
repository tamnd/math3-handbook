"""A14, Chapter 10, fig:cln-composition. The composition f(g_1, g_2) of a binary f with ternary g_1 and g_2, drawn as
wiring: each g_j reads the three inputs a_1, a_2, a_3, and f reads g_1(a) and g_2(a). Checked on {0, 1} with
f = meet, g_1 = join of a_1 and a_2, g_2 = a_3: the composition is (a_1 v a_2) ^ a_3 at all 8 inputs, and
composing with the projection p^2_1 in place of f gives g_1 back."""

from itertools import product

from mhb.figlib import figure


def comp(f, gs):
    return lambda *a: f(*(g(*a) for g in gs))


G1 = lambda a1, a2, a3: a1 | a2
G2 = lambda a1, a2, a3: a3
H = comp(lambda u, v: u & v, [G1, G2])
P1 = comp(lambda u, v: u, [G1, G2])
for a in product((0, 1), repeat=3):
    assert H(*a) == (a[0] | a[1]) & a[2]
    assert P1(*a) == G1(*a)

ALT = ("Wiring from left to right. Three inputs a1, a2, a3 each have a wire to a box g1 and to a box g2. From g1 an "
       "arrow labelled g1 of a, and from g2 an arrow labelled g2 of a, lead to a box f. An arrow leaves f, "
       "labelled f of g1, g2 at a.")


@figure("a14-cln-composition", size=(4.4, 1.9), alt=ALT)
def composition(c):
    ins = [(0.0, 2.0), (0.0, 1.0), (0.0, 0.0)]
    boxes = {"g_1": (2.2, 1.6), "g_2": (2.2, 0.4)}
    for k, p in enumerate(ins):
        c.label(p, f"a_{k + 1}", pos="left", size="scriptsize")
        c.point(p, r=1.2)
        for (x, y) in boxes.values():
            c.segment(p, (x - 0.35, y), color="muted", width=0.5)
    for name, (x, y) in boxes.items():
        c.rounded_rect(x - 0.35, y - 0.22, x + 0.35, y + 0.22, 0.06, color="series1")
        c.label((x, y), name, pos="center", size="scriptsize")
    c.rounded_rect(4.2, 0.78, 4.7, 1.22, 0.06, color="series2")
    c.label((4.45, 1.0), "f", pos="center", size="scriptsize")
    c.arrow((2.55, 1.6), (4.2, 1.12))
    c.arrow((2.55, 0.4), (4.2, 0.88))
    c.label((3.35, 1.38), "g_1(a)", pos="above", size="scriptsize")
    c.label((3.35, 0.62), "g_2(a)", pos="below", size="scriptsize")
    c.arrow((4.7, 1.0), (5.6, 1.0))
    c.label((5.6, 1.0), "f(g_1, g_2)(a)", pos="right", size="scriptsize")
