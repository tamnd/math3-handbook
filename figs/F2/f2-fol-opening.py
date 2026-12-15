"""F2, Chapter 5, fig:fol-opening. The sentence for all x there is y with x < y, read in three structures: the natural
numbers, the rational numbers and the order on four elements.

The program checks the sentence on the finite order and on a finite part of the other two orders, with a witness
y = x + 1 or y = x + 1/2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

FOUR = range(4)
assert not all(any(x < y for y in FOUR) for x in FOUR)          # false: 3 has no larger element
assert all(x < x + 1 for x in range(100))                       # in N the witness is x + 1
assert all(Fraction(k, 4) < Fraction(k, 4) + Fraction(1, 2) for k in range(-20, 20))

ALT = ("At the top, the sentence for all x there exists y with x less than y. Below, three panels. The natural numbers "
       "0, 1, 2, 3, 4 on a line, continuing to the right, with an arrow from 2 to the larger element 3: true. The "
       "rational numbers as a full line with the points 0, one half and 1, and an arrow from one half to a larger "
       "number: true. The four elements 0, 1, 2, 3 on a line, with 3 highlighted, since no element is larger: false.")

H_IN = 1.9


@figure("f2-fol-opening", size=(FULL, H_IN), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    c.label((W / 2, H - 0.35), r"\forall x \, \exists y \, (x < y)", pos="center")
    panel = W / 3
    y0 = 1.9
    for k, (title, verdict) in enumerate([(r"(\mathbb{N}, <)", "true"), (r"(\mathbb{Q}, <)", "true"),
                                          (r"(\{0, 1, 2, 3\}, <)", "false")]):
        x0 = k * panel + 0.35
        x1 = (k + 1) * panel - 0.35
        c.label(((x0 + x1) / 2, H - 1.15), title, pos="center", size="small")
        col = "accent" if verdict == "false" else "ink"
        c.text(((x0 + x1) / 2, 0.45), verdict, pos="center", size="small", color=col)
        step = (x1 - x0) / 5.2
        if k == 0:
            c.segment((x0, y0), (x1, y0), color="muted", width=0.4)
            for i in range(5):
                c.point((x0 + 0.2 + i * step, y0), str(i), pos="below", size="footnotesize")
            c.label((x1 - 0.15, y0 + 0.3), r"\dots", pos="center", size="footnotesize", color="muted")
            a, b = x0 + 0.2 + 2 * step, x0 + 0.2 + 3 * step
        elif k == 1:
            c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
            for i, lab in enumerate(["0", r"\tfrac{1}{2}", "1"]):
                c.tick((x0 + 0.4 + i * 1.5, y0))
                c.label((x0 + 0.4 + i * 1.5, y0 - 0.1), lab, pos="below", size="footnotesize")
            a, b = x0 + 0.4 + 1.5, x0 + 0.4 + 2.2
        else:
            c.segment((x0, y0), (x1, y0), color="muted", width=0.4)
            for i in range(4):
                c.point((x0 + 0.4 + i * 1.05, y0), str(i), pos="below", size="footnotesize",
                        color="accent" if i == 3 else "ink")
            last = x0 + 0.4 + 3 * 1.05
            c.text((last, y0 + 0.45), "no larger element", pos="center", size="scriptsize", color="accent")
            continue
        c.arc(((a + b) / 2, y0 + 0.05), (b - a) / 2, 0, 180, color="ink", width=0.5, arrow="<-")
        c.label(((a + b) / 2, y0 + 0.05 + (b - a) / 2), "x < y", pos="above", size="scriptsize")
