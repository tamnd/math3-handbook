"""N13, Chapter 3, fig:hht-constants. The norm of the Hilbert transform on L^p against 1/p.

The recursion c -> c + sqrt(c^2 + 1) from c = 1 gives the points for p = 2, 4, 8. The program checks that they are
cot(pi/(2p)), and that the points for the dual exponents 4/3 and 8/7 are tan(pi/(2p)) with the same values.
"""

from math import pi, sqrt, tan

from mhb.figlib import figure


def N(s):
    """The constant of Pichorides for 1/p = s."""
    return 1 / tan(pi * s / 2) if s <= 0.5 else tan(pi * s / 2)


c, p, PTS = 1.0, 2, []
for name, dual in (("2", ""), ("4", "4/3"), ("8", "8/7")):
    assert abs(c - N(1 / p)) < 1e-12 and abs(c - N(1 - 1 / p)) < 1e-12
    PTS.append((1 / p, c, name, dual))
    c, p = c + sqrt(c * c + 1), 2 * p
assert [round(q[1], 4) for q in PTS] == [1, 2.4142, 5.0273]
for k in range(1, 50):
    assert abs(N(k / 100) - N(1 - k / 100)) < 1e-9

ALT = ("The norm N_p against 1/p for 0 < 1/p < 1. A symmetric curve with the lowest value 1 at 1/p = 1/2 and a corner there. "
       "It tends to infinity at 0 and 1. Dots for p = 8, 4, 2, 4/3, 8/7 have the heights 5.03, 2.41, 1, 2.41, 5.03.")


@figure("n13-hht-constants", size=(3.9, 2.6), aspect="auto", alt=ALT)
def constants(g):
    g.axes(0, 1, 0, 7, xlabel="", ylabel="", xticks=[1 / 8, 1 / 4, 1 / 2, 3 / 4, 7 / 8, 1],
           xticklabels=[r"\frac18", r"\frac14", r"\frac12", r"\frac34", r"\frac78", "1"], yticks=[1, 2, 4, 6],
           over=0.05)
    g.label((1.05, 0), r"\frac1p", pos="right", gap=3)
    g.label((0, 7), "N_p", pos="above", gap=2)
    g.path([(1, 0), (1, 7)], color="light", width=0.6, dash="dashed")
    g.path([(k / 1000, N(k / 1000)) for k in range(91, 910)], color="accent", width=1.4)
    for s, v, name, dual in PTS:
        g.path([(s, 0), (s, v)], color="light", width=0.5)
        g.point((s, v), label=f"p = {name}", pos="above right" if name != "2" else "above", size="scriptsize", r=1.7)
        if dual:
            a, b = dual.split("/")
            g.path([(1 - s, 0), (1 - s, v)], color="light", width=0.5)
            g.point((1 - s, v), label=rf"p = \frac{{{a}}}{{{b}}}", pos="above left", size="scriptsize", r=1.7)
