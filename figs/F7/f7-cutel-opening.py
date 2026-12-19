"""F7, Chapter 4, fig:cutel-opening. A derivation of p ∧ q ⇒ q with a cut on q ∧ p, and the cut-free derivation.

OUT is what `seq -cut "λx:p ∧ q.fst ⟨snd x, fst x⟩"` prints (examples/F7/seq): the derivation in LJ + Cut that the
function FromTerm makes from the proof term, the record of the cut, and the cut-free derivation of Eliminate. The
figure draws the derivations of the premise p ∧ q ⇒ q of the last rule R→ of each: 8 rules with the cut and 2
without. The cut and the two rules for q ∧ p over it have a heavier bar and their names in a series colour.
"""

from f7cutel import draw_sc, layout_sc, parse_show, size, stex

from mhb.figlib import FULL, figure

OUT = """\
R→   ⇒ p ∧ q → q
  Cut  p ∧ q ⇒ q   cut formula q ∧ p
    R∧   p ∧ q ⇒ q ∧ p
      L∧   p ∧ q ⇒ q
        Ax   p, q ⇒ q
      L∧   p ∧ q ⇒ p
        Ax   p, q ⇒ p
    L∧   p ∧ q, q ∧ p ⇒ q
      Ax   p ∧ q, q, p ⇒ q
rules 9, cuts 1
cut on q ∧ p: premises of 5 and 2 rules, 5 steps, 2 rules after
cut-free: rules 3
R→   ⇒ p ∧ q → q
  L∧   p ∧ q ⇒ q
    Ax   p, q ⇒ q
term: λx1:p ∧ q.snd x1
"""
LINES = OUT.splitlines()
WITH = parse_show("\n".join(LINES[:9]))
WITHOUT = parse_show("\n".join(LINES[12:15]))
assert LINES[9] == "rules 9, cuts 1" and LINES[11] == "cut-free: rules 3"
assert size(WITH) == 9 and size(WITHOUT) == 3
LEFT, RIGHT = WITH["kids"][0], WITHOUT["kids"][0]
assert LEFT["rule"] == "Cut" and LEFT["cut"] == "q ∧ p" and LEFT["seq"] == RIGHT["seq"] == "p ∧ q ⇒ q"
assert (size(LEFT), size(RIGHT)) == (8, 2)
for n in (LEFT, LEFT["kids"][0], LEFT["kids"][1]):
    n.update(color="series1", bold=True)
assert LEFT["kids"][0]["seq"].endswith("⇒ q ∧ p") and "q ∧ p ⇒" in LEFT["kids"][1]["seq"]
LEFT["name"] = r"\mathrm{Cut}\ " + stex(LEFT["cut"])
ML, MR = layout_sc(LEFT), layout_sc(RIGHT)
assert (ML["depth"], MR["depth"]) == (4, 2)

H = 1.95
ROW = 0.32
ALT = ("Left: a derivation of the sequent p and q gives q with a cut on q and p. The left premise of the cut, p "
       "and q gives q and p, comes by right and from p and q gives q and p and q gives p, each by left and over an "
       "axiom. The right premise, p and q, q and p gives q, comes by left and from the axiom p and q, q, p gives "
       "q. The cut and the two rules for q and p are marked. Below it: 8 rules. An arrow marked eliminate goes to "
       "the right: the sequent p and q gives q by left and from the axiom p, q gives q. Below it: 2 rules.")


@figure("f7-cutel-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    y0 = 0.45
    x0 = 0.1
    draw_sc(c, ML, x0, y0, ROW)
    c.text((x0 + ML["cx"], 0.12), "8 rules", pos="center", size="footnotesize", color="muted")
    xr = FULL - MR["w"] - 0.35
    xa0, xa1 = x0 + ML["w"] + 0.15, xr - 0.15
    c.arrow((xa0, y0 + ROW), (xa1, y0 + ROW), width=0.6)
    c.text(((xa0 + xa1) / 2, y0 + ROW + 0.13), "eliminate", pos="center", size="footnotesize", color="muted")
    draw_sc(c, MR, xr, y0, ROW)
    c.text((xr + MR["cx"], 0.12), "2 rules", pos="center", size="footnotesize", color="muted")
