"""F10, Chapter 12, fig:tmlb-universes. Universe levels of a site and the sheafification instance.

A site is C : Type u_obj with Category.{u_hom} C, and its sheaves take values in Type u_val. Mathlib infers
HasSheafify J (Type u_val) when the values live at least as high as the objects and the morphisms, by the instance
of Sites/LeftExact (at u_val = max u_obj u_hom) and by the instance for a higher level. Our test machine compiled the
three found rows and got the error of the fourth row at Mathlib commit fc4f59e5. The program checks the rule on the
four rows, with u = 0 and v = 1 as sample values.
"""

from mhb.figlib import FULL, figure

ROWS = [  # name, objects, morphisms, values, (sample levels), found
    ("small site", "u", "u", "u", (0, 0, 0), True),
    ("any site", "u", "v", r"\max(u, v)", (0, 1, 1), True),
    ("large site", "u+1", "u", "u+1", (1, 0, 1), True),
    ("large site", "u+1", "u", "u", (1, 0, 0), False),
]
for _, _, _, _, (o, h, w), found in ROWS:
    assert found == (w >= max(o, h))

ALT = ("A table with four rows and five columns: site, objects in, morphisms in, values in, and HasSheafify. Small site: u, u, "
       "Type u, found. Any site: u, v, Type max of u and v, found. Large site: u plus 1, u, Type u plus 1, found. "
       "Large site with values in Type u: not found, drawn in the accent colour, with the note that an essentially "
       "small site repairs it.")

XS = [0.0, 1.55, 2.75, 3.95, 5.6]
DY = 0.36


@figure("f10-tmlb-universes", size=(FULL, 1.7), alt=ALT)
def universes(c):
    heads = ["site", "objects in", "morphisms in", "values in", r"\texttt{HasSheafify}"]
    for x, h in zip(XS, heads):
        c.text((x, 0.0), h, pos="right", size="scriptsize", color="muted")
    c.segment((0.0, -0.18), (7.0, -0.18), color="muted", width=0.5)
    for k, (name, o, h, w, _, found) in enumerate(ROWS):
        y = -DY * (k + 1) - 0.08
        col = "ink" if found else "accent"
        c.text((XS[0], y), name, pos="right", size="scriptsize", color=col)
        for x, s in zip(XS[1:4], (o, h, w)):
            c.text((x, y), r"\texttt{Type} " + f"${s}$", pos="right", size="scriptsize", color=col)
        c.text((XS[4], y), "found" if found else "not found", pos="right", size="scriptsize", color=col)
    c.text((XS[4], -DY * 4 - 0.38), r"repair: \texttt{EssentiallySmall.\{u\}}", pos="right", size="scriptsize",
           color="accent")
