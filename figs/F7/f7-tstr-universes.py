"""F7, Chapter 13, fig:tstr-universes. The universes of Lean as stages of the cumulative hierarchy.

The hierarchy is drawn as the usual V, with the stages as horizontal cuts. STAGES lists the cuts from the bottom up,
each with the height of the cut and the text beside it: Prop as the two truth values, the stage V_omega of the
finite sets, which does not hold N, and the stages at two inaccessible cardinals kappa_0 < kappa_1, read as Type 0
and Type 1 (Sections 13.3 and 13.4). The program checks that the cuts rise and that the shaded stages are the two
universes.
"""

from mhb.figlib import FULL, figure, tint

STAGES = [
    (0.45, r"\texttt{Prop} = \{\emptyset, \{\emptyset\}\}", "two truth values", False),
    (0.95, r"V_\omega", "the finite sets, no $\\mathbb{N}$", False),
    (1.65, r"\texttt{Type 0} = V_{\kappa_0}", "closed under $\\Pi$ and W-types", True),
    (2.35, r"\texttt{Type 1} = V_{\kappa_1}", "$\\kappa_0 < \\kappa_1$ inaccessible", True),
]
assert all(a[0] < b[0] for a, b in zip(STAGES, STAGES[1:]))
assert [s[1].split("=")[0].strip() for s in STAGES if s[3]] == [r"\texttt{Type 0}", r"\texttt{Type 1}"]

H = 2.75
XA, YA = 1.3, 0.1          # the apex of the V
SLOPE = 0.35               # half the width of the V per unit of height
ALT = ("A V-shaped drawing of the cumulative hierarchy with four horizontal cuts. From the bottom: Prop, the set of the "
       "two truth values; V omega, the finite sets, which does not hold N; Type 0 as V at an inaccessible kappa 0, "
       "closed under Pi and W-types; and Type 1 as V at a larger inaccessible kappa 1. The two universes are shaded.")


def half(y):
    return SLOPE * (y - YA)


@figure("f7-tstr-universes", size=(FULL, H), alt=ALT)
def universes(c):
    c.view(0, FULL, 0, H)
    ytop = H - 0.1
    for (y, _, _, shaded), k in zip(reversed(STAGES), (0.9, 0.8, 0, 0)):
        if shaded:
            c.region([(XA, YA), (XA + half(y), y), (XA - half(y), y)], color="series1", k=k)
    c.path([(XA - half(ytop), ytop), (XA, YA), (XA + half(ytop), ytop)], color="ink", width=0.8)
    for y, name, words, shaded in STAGES:
        col = "series1" if shaded else "ink"
        c.segment((XA - half(y), y), (XA + half(y), y), color=col, width=0.6)
        c.label((2.35, y), name, pos="right", size="scriptsize", color=col)
        c.text((3.6, y), words, pos="right", size="scriptsize", color="muted")
        c.segment((XA + half(y) + 0.05, y), (2.3, y), color="muted", width=0.3, dash="dotted")
