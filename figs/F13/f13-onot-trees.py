"""F13, Chapter 3, fig:onot-trees. All codes of norm 4 in increasing order, with their trees. The program lists the codes of
each norm up to 8 and checks the nine counts of the section.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)


def of_norm(top):
    """The codes of norm 0, 1, ..., top: a first term with the exponent e, and a rest whose first exponent is at most e."""
    out = [[()]]
    for n in range(1, top + 1):
        out.append(sorted((e,) + r for k in range(n) for e in out[k] for r in out[n - 1 - k] if not r or e >= r[0]))
    return out


ALL = of_norm(8)
assert [len(x) for x in ALL] == [1, 1, 2, 4, 9, 20, 48, 115, 286]
assert all(T.is_code(a) and T.norm(a) == n for n, x in enumerate(ALL) for a in x)
NINE = ALL[4]
assert [T.tex(a) for a in NINE] == [
    "4", r"\omega + 2", r"\omega \cdot 2", r"\omega^{2} + 1", r"\omega^{3}", r"\omega^{\omega} + 1", r"\omega^{\omega + 1}",
    r"\omega^{\omega^{2}}", r"\omega^{\omega^{\omega}}"]

HI = 1.65
ALT = ("Nine trees in a row, each with five vertices and the root at the bottom. Under them are the codes 4, omega + 2, "
       "omega times 2, omega squared + 1, omega cubed, omega to the omega + 1 with the 1 outside the exponent, omega to "
       "the power omega + 1, omega to the omega squared, and omega to the omega to the omega. The first tree has four "
       "leaves on the root, and the last one is a path.")


@figure("f13-onot-trees", size=(FULL, HI), alt=ALT)
def trees(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dx, dy = 0.33, 0.68
    wide = [max(T.leaves(a) * dx, 0.85) for a in NINE]
    gap = (W - 0.3 - sum(wide)) / (len(NINE) - 1)
    x = 0.15
    for a, w in zip(NINE, wide):
        P = T.draw(c, a, x + (w - T.leaves(a) * dx) / 2, 0.85, dx, dy, r=1.4)
        c.label((P[()][0], 0.33), T.tex(a), pos="center", size="small")
        x += w + gap
