"""A15, Chapter 10, fig:onan-types. The questions that lead to the five types.

The program checks for each type of the table which answers its row gives: the first question with the answer yes names it."""

from mhb.figlib import figure

QUESTIONS = [r"$N$ is abelian?", "$k = 1$?", "$N_x = 1$?", r"$N_x \cong T$?"]
LEAVES = ["affine", "almost simple", "twisted wreath", "diagonal", "product"]
# the answers of the table: abelian, one factor, regular socle, stabilizer isomorphic to T (None if it does not matter)
TABLE = {"affine": (True, None, True, False), "almost simple": (False, True, None, False),
         "twisted wreath": (False, False, True, False), "diagonal": (False, False, False, True),
         "product": (False, False, False, False)}
for name, answers in TABLE.items():
    first = next((i for i, a in enumerate(answers) if a), 4)
    assert LEAVES[first] == name

ALT = ("A decision tree with four questions in boxes, one below the other on a falling line to the right. The questions are: N is "
       "abelian, k = 1, N_x = 1, and N_x isomorphic to T. From each box one arrow with yes goes down to the left to a type: "
       "affine, almost simple, twisted wreath, diagonal. The arrow with no goes down to the right to the next question, and "
       "from the last question to the type product.")

DX, DY, W, H = 2.0, 1.25, 0.92, 0.3


@figure("a15-onan-types", size=(5.08, 3.1), alt=ALT)
def types(c):
    for i, q in enumerate(QUESTIONS):
        x, y = DX * i, -DY * i
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.12, width=0.8)
        c.text((x, y), q, size="footnotesize")
        yes, no = (x - DX * 0.55, y - DY), (x + DX * (1 if i < 3 else 0.75), y - DY)
        c.arrow((x - 0.35, y - H), (yes[0], yes[1] + 0.24), width=0.8, color="accent")
        c.arrow((x + 0.35, y - H), (no[0] - (0.35 if i < 3 else 0), no[1] + (H if i < 3 else 0.24)), width=0.8)
        c.text((x - 0.98, y - 0.62), "yes", size="footnotesize", color="accent")
        c.text((x + 1.3, y - 0.5), "no", size="footnotesize")
        c.text(yes, LEAVES[i], size="footnotesize", color="accent")
    c.text(no, LEAVES[4], size="footnotesize", color="accent")
