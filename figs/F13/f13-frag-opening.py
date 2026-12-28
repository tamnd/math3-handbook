"""F13, Chapter 8, fig:frag-opening. Four theorems with their induction formulas, and the quantifiers of these formulas marked.
"""

from mhb.figlib import FULL, figure, tint

# theorem, quantifiers with a flag for "has a bound", the rest of the formula, words
ROWS = [
    ("addition commutes", [], "y + x = x + y", "none"),
    ("division with remainder", [(r"\exists q \le x", True), (r"\exists r < y", True)], r"x = y \cdot q + r", "two, with bounds"),
    ("powers of two exist", [(r"\exists y", False)], "y = 2^x", "one, without a bound"),
    ("the function of Ackermann has values", [(r"\forall y", False), (r"\exists z", False)], "A(x, y) = z", "two, without a bound"),
]
assert [len(q) for _, q, _, _ in ROWS] == [0, 2, 1, 2]

HI = 2.15
ALT = ("A table with three columns: theorem, induction formula, quantifiers. The quantifiers stand in boxes in front of the rest of the "
       "formula. Row one, addition commutes, has no box. Row two, division with remainder, has two pale boxes with dashed edges: there is "
       "q up to x, and there is r below y. Row three, powers of two exist, has one dark box: there is y. Row four, the function of Ackermann "
       "has values, has two dark boxes: first for all y, then there is z.")


@figure("f13-frag-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    body = 8.2
    for x, words in ((0.1, "theorem"), (body - 2.9, "induction formula"), (W - 0.1, "quantifiers")):
        c.text((x, H - 0.25), words, pos="left" if x > 12 else "right", size="footnotesize", color="muted", gap=0)
    c.segment((0.1, H - 0.52), (W - 0.1, H - 0.52), color="muted", width=0.5)
    for i, (name, signs, rest, words) in enumerate(ROWS):
        y = H - 1.05 - 1.2 * i
        if len(name) < 30:
            c.text((0.1, y), name, pos="right", size="small", gap=0)
        else:
            c.text((0.1, y + 0.2), "the function of", pos="right", size="small", gap=0)
            c.text((0.1, y - 0.22), "Ackermann has values", pos="right", size="small", gap=0)
        x = body - 0.1
        for tex, bound in reversed(signs):
            w = 1.35 if bound else 0.8
            c.rounded_rect(x - w, y - 0.3, x, y + 0.3, 0.08, width=0.6 if bound else 1.2, dash="dashed" if bound else "solid",
                           color="muted" if bound else "accent", fill="white" if bound else tint("accent", 0.75))
            c.label((x - w / 2, y), tex, pos="center", size="small")
            x -= w + 0.12
        c.label((body, y), rest, pos="right", size="small", gap=0)
        c.text((W - 0.1, y), words, pos="left", size="footnotesize", color="muted", gap=0)
