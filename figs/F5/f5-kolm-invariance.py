"""F5, Chapter 12, fig:kolm-invariance. The proof of the invariance theorem.

Top: a description p of x for the machine M_e. Bottom: the description e-hat p of x for U, with a brace over the code
e-hat, the cost that does not depend on x. The code drawn is that of e = 5, checked against code and str_of.
"""

from f5kit import box
from f5kolm import code, decode_code, str_of

from mhb.figlib import FULL, figure, tint

E = 5
EHAT = code(str_of(E))
assert EHAT == "11010" and decode_code(EHAT + "011") == (str_of(E), "011")

ALT = ("Two lines. Top: a box with the program p, an arrow into the machine M_e, an arrow to the string x. Bottom: "
       "a box with the code of e followed by p, an arrow into the universal machine U, an arrow to the same x. A "
       "brace over the code of e says that its length is the same for every x.")


def bits(c, x0, y, s, accent):
    for i, ch in enumerate(s):
        c.path([(x0 + 0.3 * i, y), (x0 + 0.3 * (i + 1), y), (x0 + 0.3 * (i + 1), y - 0.36), (x0 + 0.3 * i, y - 0.36)],
               closed=True, color="ink", width=0.4, fill=tint("accent", 0.7) if accent else "white")
        c.label((x0 + 0.3 * i + 0.15, y - 0.18), rf"\mathtt{{{ch}}}", pos="center", size="footnotesize")


@figure("f5-kolm-invariance", size=(FULL * 0.8, 1.5), alt=ALT)
def invariance(c):
    c.view(-0.9, 7.6, -1.85, 0.75)
    bits(c, 1.5, 0.18, "011", False)
    c.label((1.95, 0.45), "p", pos="center", size="footnotesize")
    c.arrow((2.5, 0.0), (3.8, 0.0))
    box(c, 3.8, -0.25, 5.4, 0.25, "M_e", math=True)
    c.arrow((5.4, 0.0), (6.6, 0.0))
    c.label((6.7, 0.0), "x", pos="right")
    bits(c, 0.0, -0.92, EHAT, True)
    bits(c, 1.5, -0.92, "011", False)
    c.brace((1.5, -1.32), (0.0, -1.32), label=r"\lvert \hat{e} \rvert \text{ bits, the same for every } x", size="scriptsize")
    c.arrow((2.5, -1.1), (3.8, -1.1))
    box(c, 3.8, -1.35, 5.4, -0.85, "U", math=True)
    c.arrow((5.4, -1.1), (6.6, -1.1))
    c.label((6.7, -1.1), "x", pos="right")
    c.label((0.75, -0.6), rf"\hat{{e}},\ e = {E}", pos="center", size="scriptsize", color="accent")
