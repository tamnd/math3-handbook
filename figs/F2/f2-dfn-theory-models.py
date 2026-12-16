"""F2, Chapter 9, fig:dfn-theory-models. Left: the models of a complete theory, all in one class of elementarily
equivalent structures. Right: the models of the theory of linear orders, split by the sentence sigma that says there
is a least element.

The program records which of the four sample orders have a least element: N and {0, 1} have one, Z and Q do not.
"""

from mhb.figlib import FULL, figure

HAS_LEAST = {"N": True, "{0,1}": True, "Z": False, "Q": False}
assert [k for k, v in HAS_LEAST.items() if v] == ["N", "{0,1}"]

ALT = ("Two rounded boxes. Left box, labelled Mod of T for a complete theory T, holds three points A, B and C and the "
       "note: all elementarily equivalent. Right box, labelled linear orders, is cut by a dashed line into two parts. "
       "The left part, sigma true, holds N with its order and the order on 0 and 1. The right part, sigma false, holds "
       "Z and Q with their orders.")

H_IN = 1.55


@figure("f2-dfn-theory-models", size=(FULL, H_IN), alt=ALT)
def theory_models(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y0, y1 = 0.15, H - 0.55
    c.rounded_rect(0.1, y0, 4.9, y1, 0.25, color="accent", width=0.6)
    c.label((2.5, y1), r"\operatorname{Mod}(T), \ T \text{ complete}", pos="above", size="small")
    for p, n in [((1.2, 2.1), r"\mathfrak{A}"), ((2.6, 1.6), r"\mathfrak{B}"), ((3.9, 2.2), r"\mathfrak{C}")]:
        c.point(p, label=n, pos="above")
    c.text((2.5, 0.6), "all elementarily equivalent", size="footnotesize", color="accent")
    x0, x1 = 5.6, W - 0.1
    xm = 0.5 * (x0 + x1)
    c.rounded_rect(x0, y0, x1, y1, 0.25, color="muted", width=0.6)
    c.label((xm, y1), r"\text{linear orders}", pos="above", size="small")
    c.segment((xm, y0 + 0.1), (xm, y1 - 0.1), color="muted", width=0.5, dash="dashed")
    c.label((0.5 * (x0 + xm), y1 - 0.35), r"\sigma \text{ true}", pos="center", size="footnotesize",
            color="accent")
    c.label((0.5 * (xm + x1), y1 - 0.35), r"\sigma \text{ false}", pos="center", size="footnotesize",
            color="accent")
    c.point((x0 + 1.0, 1.5), label=r"(\mathbb{N}, <)", pos="below")
    c.point((x0 + 2.6, 2.0), label=r"(\{0, 1\}, <)", pos="below")
    c.point((xm + 1.0, 2.0), label=r"(\mathbb{Z}, <)", pos="below")
    c.point((xm + 2.6, 1.5), label=r"(\mathbb{Q}, <)", pos="below")
