"""F7, Chapter 5, fig:sysf-free-theorem. The free theorem of lists for rev, as a commuting square.

OUT is what `sysf -free` prints for r = rev (examples/F7/sysf): the normal forms of map f (r l) and of the rebuilt
r l′, for the list l = [u, v, w] with free entries and a free function f. The figure reads the list [f w, f v, f u]
from the normal form (a fold with c for cons and n for nil), checks that both paths give it, and draws the square.
"""

import re

from mhb.figlib import FULL, figure

OUT = """\
r = rev : ∀A.List A → List A
  map f (r l)    λc.λn.c(fw)(c(fv)(c(fu)n))
  r l′ cons nil  λc.λn.c(fw)(c(fv)(c(fu)n))
  equal true
"""
LINES = OUT.splitlines()
assert LINES[0] == "r = rev : ∀A.List A → List A" and LINES[3].strip() == "equal true"
LHS, RHS = LINES[1].split()[-1], LINES[2].split()[-1]
assert LHS == RHS


def entries(nf):
    """The entries of a list in normal form λc.λn.c a1 (c a2 (... n))."""
    assert nf.startswith("λc.λn.")
    return re.findall(r"c\(f(\w)\)", nf)


assert entries(LHS) == ["w", "v", "u"]
TOP = ["u", "v", "w"]
assert entries(LHS) == TOP[::-1]


def lst(xs, f=False):
    return "[" + ", ".join((rf"f\,{x}" if f else x) for x in xs) + "]"


CORNERS = {"tl": lst(TOP), "tr": lst(TOP[::-1]), "bl": lst(TOP, True), "br": lst(entries(LHS), True)}

H = 1.85
ALT = ("A square. Top left the list u, v, w; an arrow marked rev at B goes right to the list w, v, u. Bottom left "
       "the list f u, f v, f w; an arrow marked rev at C goes right to the list f w, f v, f u. Arrows marked map f go "
       "down on both sides. Both paths from the top left corner end at the list f w, f v, f u.")


@figure("f7-sysf-free-theorem", size=(FULL, H), alt=ALT)
def free_theorem(c):
    c.view(0, FULL, 0, H)
    xl, xr = 1.25, 4.05
    yt, yb = H - 0.3, 0.3
    c.label((xl, yt), CORNERS["tl"], pos="center")
    c.label((xr, yt), CORNERS["tr"], pos="center")
    c.label((xl, yb), CORNERS["bl"], pos="center")
    c.label((xr, yb), CORNERS["br"], pos="center", color="series1")
    c.arrow((xl + 0.55, yt), (xr - 0.55, yt), width=0.6)
    c.label(((xl + xr) / 2, yt + 0.05), r"\mathrm{rev}\,[B]", pos="above", size="footnotesize", gap=1)
    c.arrow((xl + 0.85, yb), (xr - 0.85, yb), width=0.6)
    c.label(((xl + xr) / 2, yb + 0.05), r"\mathrm{rev}\,[C]", pos="above", size="footnotesize", gap=1)
    for x, side in ((xl, "left"), (xr, "right")):
        c.arrow((x, yt - 0.2), (x, yb + 0.2), width=0.6, color="series2")
        c.label((x + (-0.08 if side == "left" else 0.08), (yt + yb) / 2), r"\mathrm{map}\,f", pos=side,
                size="footnotesize", color="series2", gap=0)
