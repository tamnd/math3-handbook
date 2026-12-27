"""F13, Chapter 8, fig:frag-consistency. The two halves of the proof that one level proves the level below consistent.
"""

from mhb.figlib import FULL, figure, tint

HI = 2.75
ALT = ("Two frames side by side. Left frame, with the title derivations in I sigma n: a wide triangle with its point down has the "
       "words all kinds of formulas, and its point is the sequent 0 is 1. An arrow with the words remove free cuts leads to a taller and narrower triangle with the "
       "words only sigma n and pi n, and the same end. Right frame, with the title I sigma n plus 1 reads them: four lines, "
       "one below the other, joined by arrows that go down. They are: axioms, true. Rules and cuts, true. Induction rule, true. The end 0 is 1, true. Below stand "
       "the words: but it is false, a contradiction.")


@figure("f13-frag-consistency", size=(FULL, HI), alt=ALT)
def consistency(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    cut = 6.9
    for x0, x1, k in ((0.05, cut - 0.15, 0.93), (cut + 0.15, W - 0.05, 0.85)):
        c.rounded_rect(x0, 0.05, x1, H - 0.05, 0.12, width=0.7, color="muted", fill=tint("accent", k))
    c.label((cut / 2, H - 0.35), r"\text{derivations in } \mathsf{I}\Sigma_n", pos="center", size="small")
    c.label(((cut + W) / 2, H - 0.35), r"\mathsf{I}\Sigma_{n + 1} \text{ reads them}", pos="center", size="small")

    def tree(x, half, top, end=1.05):
        c.polygon([(x - half, top), (x + half, top), (x, end)], fill="white", color="ink", width=0.8)
        c.label((x, end - 0.3), "0 = 1", pos="center", size="small")

    tree(1.75, 1.35, 3.6)
    c.text((1.75, 3.2), "all kinds", size="footnotesize")
    c.text((1.75, 2.8), "of formulas", size="footnotesize")
    tree(5.35, 0.95, 5.3)
    c.text((5.35, 4.9), "only", size="footnotesize")
    c.label((5.35, 4.45), r"\Sigma_n, \Pi_n", pos="center", size="footnotesize")
    c.arrow((2.75, 2.2), (4.55, 2.2), width=1.3, color="accent")
    c.text((3.55, 1.85), "remove", size="footnotesize", color="accent")
    c.text((3.55, 1.5), "free cuts", size="footnotesize", color="accent")
    left, right = cut + 0.45, W - 0.3
    rows = [("axioms", 4.85), ("rules and cuts", 3.7), ("induction rule", 2.55), (None, 1.4)]
    for words, y in rows:
        c.rounded_rect(left, y - 0.32, left + 2.7, y + 0.32, 0.08, width=0.7, color="ink", fill="white")
        if words:
            c.text((left + 1.35, y), words, size="footnotesize")
        else:
            c.label((left + 1.35, y), r"\text{the end } 0 = 1", pos="center", size="footnotesize")
        c.text((right, y), r"$\mathrm{Tr}$: true", pos="left", size="footnotesize", color="accent", gap=0)
        c.segment((left + 2.75, y), (right - 1.15, y), width=0.5, color="accent", dash="dotted")
    for (_, y), (_, z) in zip(rows, rows[1:]):
        c.arrow((left + 1.35, y - 0.35), (left + 1.35, z + 0.36), width=0.9, color="accent")
    c.text(((cut + W) / 2, 0.6), "but it is false: a contradiction", size="footnotesize", color="ink")
