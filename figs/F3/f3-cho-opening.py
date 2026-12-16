"""F3, Chapter 7, fig:cho-opening. The four principles of Chapter 7 and the arrows of their equivalence.

Each arrow is one implication over ZF, with the section that proves it. Together the arrows make the four principles
equivalent: from each box a path of arrows reaches each other box.
"""

from mhb.figlib import FULL, figure, tint

BOX = {"AC": (0.0, 1.6), "WO": (4.4, 1.6), "Zorn": (0.0, 0.0), "Comp": (4.4, 0.0)}
NAME = {"AC": "axiom of choice", "WO": "well-ordering theorem", "Zorn": "Zorn's lemma", "Comp": "comparability"}
ARROWS = [("AC", "WO", "7.2"), ("WO", "AC", "7.4"), ("AC", "Zorn", "7.3"), ("Zorn", "AC", "7.4"),
          ("WO", "Comp", "7.4"), ("Comp", "WO", "7.4")]


def reach(a):
    seen, todo = {a}, [a]
    while todo:
        x = todo.pop()
        for p, q, _ in ARROWS:
            if p == x and q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


assert all(reach(a) == set(BOX) for a in BOX)

ALT = ("Four boxes: the axiom of choice at top left, the well-ordering theorem at top right, Zorn's lemma at bottom "
       "left and the comparability of sets at bottom right. Pairs of arrows join choice and well-ordering (Sections 7.2 "
       "and 7.4), choice and Zorn's lemma (Sections 7.3 and 7.4), and well-ordering and comparability (Section 7.4).")

W, H = 1.5, 0.28


@figure("f3-cho-opening", size=(FULL * 0.8, 2.6), alt=ALT)
def opening(c):
    for k, (x, y) in BOX.items():
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.12, color="ink", width=0.6, fill=tint("accent", 0.9))
        c.text((x, y), NAME[k], size="footnotesize")
    off = 0.12
    for p, q, sec in ARROWS:
        (x0, y0), (x1, y1) = BOX[p], BOX[q]
        if y0 == y1:
            s = 1 if x1 > x0 else -1
            y = y0 + off * s
            c.arrow((x0 + s * W, y), (x1 - s * W, y), width=0.5)
            c.text(((x0 + x1) / 2, y + 0.16 * s), sec, size="scriptsize")
        else:
            s = 1 if y1 > y0 else -1
            x = x0 - off * s
            c.arrow((x, y0 + s * H), (x, y1 - s * H), width=0.5)
            c.text((x - 0.3 * s, (y0 + y1) / 2), sec, size="scriptsize")
