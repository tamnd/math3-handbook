"""F1, Chapter 1, fig:stmt-argument-forms. Modus ponens and modus tollens drawn on the arrow p => q.

(a) p is given, so q follows. (b) q fails, so p fails. The program checks both forms with the truth table: in each
row where the premises are true, the conclusion is true.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint


def imp(a, b):
    return (not a) or b


TT = list(product([True, False], repeat=2))
assert all(q for p, q in TT if imp(p, q) and p)                # modus ponens
assert all(not p for p, q in TT if imp(p, q) and not q)        # modus tollens

ALT = ("Two panels, each with a box p, an arrow to a box q. (a) The box p is marked given, and the box q is marked "
       "so. (b) A box not p, with an arrow to a box not q. The box not q is marked given, and the box not p is "
       "marked so.")


def boxes(c, given, concl, neg):
    w, h = 0.7, 0.55
    for x, name in ((0, "p"), (2.4, "q")):
        hot = name in (given, concl)
        c.rounded_rect(x - w / 2, -h / 2, x + w / 2, h / 2, 0.1, color="accent" if name == concl else "ink",
                       width=1.1 if name == concl else 0.6,
                       fill=tint("accent", 0.8) if name == given else "white")
        c.label((x, 0), (r"\neg " if neg else "") + name, pos="center")
    c.arrow((w / 2 + 0.05, 0), (2.4 - w / 2 - 0.05, 0), label=r"p \Rightarrow q", at=0.5, pos="above")
    gx = 0 if given == "p" else 2.4
    cx = 2.4 if concl == "q" else 0
    c.text((gx, -0.5), "given", pos="below")
    c.text((cx, -0.5), "so", pos="below", color="accent")


@figure("f1-argument-forms", size=(FULL, 1.25), panels=2, alt=ALT)
def forms(a, b):
    boxes(a, "p", "q", False)
    a.caption = "modus ponens"
    boxes(b, "q", "p", True)
    b.caption = "modus tollens"
