"""F7, Chapter 11, fig:idty-lean. Where the equality of Lean sits, and why univalence cannot join the two levels.

The lower box is the universe Prop, where Bool = Bool has one proof up to the rule of proof irrelevance. The upper
box is a universe Type u, where Bool ≃ Bool has the terms that the program finds: the maps from a set of two
elements to itself with a left and a right inverse, two of them. Univalence would need a bijection between the two
sets of terms, and the program checks that the sizes 2 and 1 differ.
"""

from f7idty import bijective, maps
from mhb.figlib import FULL, figure

H = 2.0
EQUIVS = [f for f in maps(2, 2) if bijective(f, 2, 2)]
PROOFS = 1                      # proof irrelevance: any two proofs of Bool = Bool are the same
assert len(EQUIVS) == 2 and len(EQUIVS) != PROOFS
BOXES = {"Prop": (0.15, 0.75), "Type": (1.15, 1.85)}
DOTX = 3.75
ALT = ("Two boxes, one above the other. The lower box is the universe Prop; it holds a = b, and the type Bool = Bool "
       "in it has one proof, so UIP and axiom K hold by definition. The upper box is a universe Type u; it holds "
       "alpha equivalent to beta, and the type Bool equivalent to Bool in it has two terms, id and not. A dashed "
       "arrow marked univalence goes from the two terms above to the one proof below, and it is crossed out, since "
       "2 is not 1.")


@figure("f7-idty-lean", size=(FULL, H), alt=ALT)
def lean_figure(c):
    c.view(0, FULL, 0, H)
    for name, (y0, y1) in BOXES.items():
        col = "series1" if name == "Prop" else "series2"
        c.rounded_rect(0.3, y0, FULL - 0.3, y1, 0.12, color=col, width=0.7)
        c.label((0.4, y1 - 0.05), r"\mathrm{Prop}" if name == "Prop" else r"\mathrm{Type}\,u", pos="below right",
                color=col)
    c.label((1.9, 0.5), "a = b", pos="center")
    c.text((1.9, 0.27), "UIP and axiom K by definition", size="scriptsize", color="muted")
    c.label((1.9, 1.55), r"\alpha \simeq \beta", pos="center")
    c.text((1.9, 1.32), "many terms", size="scriptsize", color="muted")
    c.label((DOTX + 0.45, 0.6), r"\mathrm{Bool} = \mathrm{Bool}", pos="right", size="footnotesize", color="series1")
    c.point((DOTX, 0.45), r"\mathrm{rf\mkern1mu l}", pos="below", color="series1", size="footnotesize")
    c.label((DOTX + 0.45, 1.65), r"\mathrm{Bool} \simeq \mathrm{Bool}", pos="right", size="footnotesize",
            color="series2")
    tops = [(DOTX - 0.25, 1.5), (DOTX + 0.25, 1.5)]
    c.points(tops, [r"\mathrm{id}", r"\mathrm{not}"], pos=["left", "right"], color="series2", size="footnotesize")
    for q in tops:
        c.arrow((q[0], q[1] - 0.07), (DOTX, 0.52), color="muted", width=0.5, dash="dashed")
    m = (DOTX, 0.98)
    c.segment((m[0] - 0.08, m[1] - 0.08), (m[0] + 0.08, m[1] + 0.08), color="ink", width=0.9)
    c.segment((m[0] - 0.08, m[1] + 0.08), (m[0] + 0.08, m[1] - 0.08), color="ink", width=0.9)
    c.text((DOTX + 0.2, m[1]), "univalence", pos="right", size="scriptsize")
    c.label((DOTX - 0.2, m[1]), r"2 \neq 1", pos="left", size="footnotesize")
