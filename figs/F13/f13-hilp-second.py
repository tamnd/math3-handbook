"""F13, Chapter 1, fig:hilp-second. The proof of the second incompleteness theorem in two boxes, the part in PRA and the
part in T. The program checks the propositional steps of the picture with a truth table.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

# In PRA, with g, bg, bbg, bb for G, Box G, Box Box G, Box bottom: Step 1, the third condition and the equivalence for G
# give Con -> G.
for g, bg, bbg, bb in product([False, True], repeat=4):
    step1 = not bg or not bbg or bb
    third = not bg or bbg
    fixed = g == (not bg)
    if step1 and third:
        assert not bg or bb
        if fixed:
            assert bb or g          # Con_T -> G, where Con_T is "not Box bottom"

HI = 2.2
ALT = ("Two boxes, one above the other. The upper box is PRA. At its left is Box G. One arrow goes up from Box G to Box "
       "Box G, with the words third condition. Another arrow goes down to Box of (Box G implies bottom), with the words "
       "equivalence for G. From these two an arrow each leads to Box bottom. An arrow with the words turned around "
       "leads to the formula Con implies G. The lower box is T, under the assumption that T proves Con. It has Con, "
       "then G, then not G, with an arrow from each to the next, and at the end the words T is not consistent.")


@figure("f13-hilp-second", size=(FULL, HI), alt=ALT)
def second(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    box = r"\mdlgwhtsquare "
    split = 1.75
    c.rounded_rect(0.03, split + 0.2, W - 0.03, H - 0.03, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.rounded_rect(0.03, 0.03, W - 0.03, split, 0.15, color="ink", width=0.6, fill="white")
    c.label((0.2, H - 0.32), r"\mathsf{PRA}", pos="right", size="small", color="accent", gap=0)
    c.label((0.2, split - 0.3), r"T", pos="right", size="small", gap=0)
    m = (split + 0.2 + H) / 2
    up, lo = m + 0.75, m - 0.85
    c.label((1.0, m), box + "G", pos="center", size="normalsize")
    c.label((5.2, up), box + box + "G", pos="center", size="normalsize")
    c.label((5.2, lo), box + r"(" + box + r"G \to \bot)", pos="center", size="normalsize")
    c.label((8.0, m), box + r"\bot", pos="center", size="normalsize")
    c.label((11.7, m), r"\mathrm{Con}_T \to G", pos="center", size="normalsize", color="accent")
    c.arrow((1.45, m + 0.15), (4.6, up), width=0.8)
    c.arrow((1.45, m - 0.15), (3.95, lo + 0.05), width=0.8)
    c.text((2.95, up - 0.1), "third condition", pos="left", size="footnotesize", gap=0)
    c.text((2.55, lo + 0.05), "equivalence for $G$", pos="left", size="footnotesize", gap=0)
    c.arrow((5.8, up - 0.05), (7.65, m + 0.2), width=0.8)
    c.arrow((6.4, lo + 0.1), (7.65, m - 0.2), width=0.8)
    c.arrow((8.4, m), (10.5, m), width=0.8)
    c.text((9.45, m + 0.05), "turned around", pos="above", size="footnotesize")
    y = 0.85
    c.label((1.4, y), r"\mathrm{Con}_T", pos="center", size="normalsize")
    c.label((5.2, y), r"G", pos="center", size="normalsize")
    c.label((8.8, y), r"\neg G", pos="center", size="normalsize")
    c.arrow((2.0, y), (4.95, y), width=0.8)
    c.arrow((5.45, y), (8.35, y), width=0.8)
    c.text((3.5, y + 0.05), "by the upper box", pos="above", size="footnotesize")
    c.text((6.9, y + 0.05), "first condition", pos="above", size="footnotesize")
    c.text((11.3, y), "$T$ is not consistent", pos="center", size="small")
