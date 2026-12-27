"""D14, Chapter 10, fig:ipsp-game-tree. The value of the game in ex:ipsp-game by sums and maxima.

The program counts the coin words for each question and answer.
"""

from itertools import product

from mhb.figlib import figure, tint

WINS = {(q, a): sum(1 for b, e in product((0, 1), repeat=2) if b * e == q and b == a) for q in (0, 1) for a in (0, 1)}
assert WINS == {(0, 0): 2, (0, 1): 1, (1, 0): 0, (1, 1): 1}
BEST = {q: max((0, 1), key=lambda a: WINS[q, a]) for q in (0, 1)}
VALUE = sum(WINS[q, BEST[q]] for q in (0, 1))
assert BEST == {0: 0, 1: 1} and VALUE == 3

ALT = ("A tree with its root at the top. The root has the words sum and 2 + 1 = 3. Two lines go down to the questions q = 0 and q = 1. The box under q = 0 has the words maximum 2, and the box under q = 1 has maximum 1. "
       "From each of them two lines go down to the answers a = 0 and a = 1. The leaves have the numbers 2 and 1 under q = 0, and 0 and 1 under q = 1. "
       "The lines to the answer 0 under q = 0 and to the answer 1 under q = 1 are heavy and coloured.")

ROOT, MID, LEAF = (0, 3.0), {0: (-2.6, 1.55), 1: (2.6, 1.55)}, {0: -1.35, 1: 1.35}


@figure("d14-ipsp-game-tree", size=(4.6, 1.95), alt=ALT)
def draw(c):
    for q, m in MID.items():
        c.segment(ROOT, m, width=0.9)
        c.label(((ROOT[0] + m[0]) / 2, (ROOT[1] + m[1]) / 2), f"q = {q}", pos="above left" if q == 0 else "above right", size="footnotesize")
        for a, dx in LEAF.items():
            p, on = (m[0] + dx, 0.0), BEST[q] == a
            c.segment(m, p, width=2.0 if on else 0.9, color="accent" if on else "ink")
            c.label(((m[0] + p[0]) / 2, (m[1] + p[1]) / 2 - 0.05), f"a = {a}", pos="left" if a == 0 else "right", size="footnotesize", gap=6)
            c.circle(p, 0.3, width=0.8, fill="white")
            c.label(p, str(WINS[q, a]), pos="center", size="small")
        c.rounded_rect(m[0] - 1.15, m[1] - 0.29, m[0] + 1.15, m[1] + 0.29, 0.1, width=0.8, fill="white")
        c.text(m, f"maximum ${WINS[q, BEST[q]]}$", size="small")
    c.rounded_rect(-1.45, 2.71, 1.45, 3.29, 0.1, width=0.8, fill=tint("accent", 0.8))
    c.text(ROOT, "sum $2 + 1 = 3$", size="small")
    c.view(-5.0, 5.0, -0.45, 3.45)
