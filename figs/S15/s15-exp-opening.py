"""S15, Chapter 1, fig:exp-opening.

(a) The thickness of a sheet of 0.1 mm after 0 to 5 folds: bars of height 0.1 * 2^n mm, with the number of layers
2^n on top. (b) The top face of the folded sheet: the sheet (a rectangle with sides in the ratio of A4 paper) is
halved three times, and the part left after 3 folds, 1/8 of the sheet, is shaded.
"""

from mhb.figlib import FULL, figure, style

LAYERS = [2 ** n for n in range(6)]
assert LAYERS == [1, 2, 4, 8, 16, 32]
W, H = 4.2, 2.97                      # the sheet, in the ratio 297 : 210 of A4 paper (turned)
# three folds: halve the width, then the height, then the width again
parts = [(W, H), (W / 2, H), (W / 2, H / 2), (W / 4, H / 2)]
assert abs(parts[3][0] * parts[3][1] - W * H / 8) < 1e-12


@figure("s15-exp-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1.25, 1), alt="Left: six bars for 0 to 5 folds; each bar is twice as high as the one before, with 1, 2, 4, 8, 16 and 32 layers written on top. Right: a sheet of paper with dashed fold lines; one eighth of it is shaded.")
def opening(a, b):
    a.axes(0, 6.7, 0, 3.4, xlabel="", ylabel="", xticks=range(1, 7), xticklabels=[str(n) for n in range(6)],
           yticks=[1, 2, 3], yticklabels=["1", "2", "3"])
    a.text((3.5, -0.75), "number of folds", pos="center", size="footnotesize")
    a.text((0.15, 3.75), "thickness in mm", pos="right", size="footnotesize")
    for m, k in enumerate(LAYERS):
        n, h = m + 1, 0.1 * k
        a.polygon([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, h), (n - 0.3, h)], fill="accent!35",
                  color="accent", width=style.VECTOR)
        a.label((n, h), str(k), pos="above", size="footnotesize")
    a.caption = "layers after each fold"
    b.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=style.VECTOR)
    w, h = parts[3]
    b.region([(0, 0), (w, 0), (w, h), (0, h)], color="accent", k=0.55, edge="accent")
    b.segment((W / 2, 0), (W / 2, H), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((0, H / 2), (W / 2, H / 2), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((W / 4, 0), (W / 4, H / 2), color="muted", width=style.CONSTR, dash="dashed")
    b.label((w / 2, h / 2), r"\tfrac{1}{8}", pos="center")
    b.text((3 * W / 4, H / 2), "1st fold", pos="center", size="footnotesize", color="muted")
    b.text((W / 4, 3 * H / 4), "2nd fold", pos="center", size="footnotesize", color="muted")
    b.caption = "the top face after 3 folds"
