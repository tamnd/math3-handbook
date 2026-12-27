"""F13, Chapter 1, fig:hilp-questions. The five questions about a theory and the chapters that answer them for Peano
arithmetic. The program checks that each question has one chapter and that the chapters 8 to 12 are the rest.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

QUESTIONS = [("Which induction proves that it is consistent?", 4), ("Which ordinals does it prove well-ordered?", 4),
             ("Which functions does it prove total?", 5), ("Which true statements does it miss?", 6),
             ("Over which weaker theory is it conservative?", 7)]
TITLES = {4: "Gentzen's proof", 5: "Provable totality", 6: "Independence", 7: "Dialectica"}
assert sorted({k for _, k in QUESTIONS}) == [4, 5, 6, 7]
REST = {"weaker theories": [8, 9], "stronger theories": [10, 11, 12]}
assert sum(REST.values(), []) == list(range(8, 13))

HI = 2.75
ALT = ("On the left are five boxes with questions about a theory. Which induction proves that it is consistent? Which "
       "ordinals does it prove well-ordered? Which functions does it prove total? Which true statements does it miss? "
       "Over which weaker theory is it conservative? On the right are four boxes with chapters. Arrows lead from the "
       "first two questions to Chapter 4, Gentzen's proof, from the third to Chapter 5, Provable totality, from the "
       "fourth to Chapter 6, Independence, and from the last to Chapter 7, Dialectica. A wide box below says: the same "
       "questions for weaker theories in Chapters 8 and 9, and for stronger theories in Chapters 10 to 12.")


@figure("f13-hilp-questions", size=(FULL, HI), alt=ALT)
def questions(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    h, step = 0.76, 1.03
    qx, cx = (0.03, 7.6), (9.1, W - 0.03)
    ys = [H - 0.42 - i * step for i in range(5)]
    for (s, _), y in zip(QUESTIONS, ys):
        assert text_size(s, "small")[0] < qx[1] - qx[0] - 0.1, s
        c.rounded_rect(qx[0], y - h / 2, qx[1], y + h / 2, 0.12, color="ink", width=0.6, fill="white")
        c.text(((qx[0] + qx[1]) / 2, y), s, pos="center", size="small")
    for k in (4, 5, 6, 7):
        mine = [y for (_, q), y in zip(QUESTIONS, ys) if q == k]
        y = sum(mine) / len(mine)
        c.rounded_rect(cx[0], min(mine) - h / 2, cx[1], max(mine) + h / 2, 0.12, color="accent", width=0.6,
                       fill=tint("accent", 0.88))
        c.text(((cx[0] + cx[1]) / 2, y + 0.18), f"Chapter {k}", pos="center", size="small", color="accent")
        c.text(((cx[0] + cx[1]) / 2, y - 0.18), TITLES[k], pos="center", size="footnotesize")
        for z in mine:
            c.arrow((qx[1] + 0.06, z), (cx[0] - 0.06, z), width=0.8)
    c.rounded_rect(0.03, 0.03, W - 0.03, 0.03 + h, 0.12, color="muted", width=0.6, fill="white")
    c.text((W / 2, 0.03 + h / 2), "The same questions: weaker theories in Chapters 8 and 9, stronger ones in "
           "Chapters 10 to 12", pos="center", size="footnotesize")
