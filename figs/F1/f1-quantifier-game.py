"""F1, Chapter 2, fig:quant-quantifier-game. Two statements over the integers as games of Doubter and Prover.

(a) forall x exists y, x + y = 0: the Doubter picks x = 17, the Prover answers -17 and wins. (b) exists y forall x,
x + y = 0: the Prover must pick first, say y = 5, and the Doubter answers x = 1 - y = -4. The program checks that the
answer rules win on a range of moves.
"""

from mhb.figlib import FULL, figure, tint

for x in range(-50, 51):
    assert x + (-x) == 0                       # the Prover's rule in (a) always wins
for y in range(-50, 51):
    assert (1 - y) + y != 0                    # the Doubter's rule in (b) always wins

ALT = ("Two panels, each with three boxes from top to bottom joined by arrows. (a) Doubter, for all x: x equals 17. "
       "Prover, there exists y: y equals minus 17. Check: 17 plus minus 17 equals 0, the Prover wins. (b) Prover, "
       "there exists y: y equals 5. Doubter, for all x: x equals minus 4. Check: minus 4 plus 5 equals 1, not 0, the "
       "Doubter wins.")

W, H, GAP = 1.9, 0.42, 0.75


def game(c, moves, result, prover_wins):
    for k, (who, quant, move) in enumerate(moves + [("", "", result)]):
        y = -GAP * k
        last = k == len(moves)
        win = last and prover_wins
        c.rounded_rect(0, y - H / 2, W, y + H / 2, 0.08, color="accent" if win else "ink",
                       width=1.0 if win else 0.6, fill=tint("accent", 0.85) if who == "Prover" else "white")
        c.label((W / 2, y), move, pos="center", size="footnotesize")
        if who:
            c.text((-0.1, y + 0.08), who, pos="left", size="footnotesize")
            c.label((-0.1, y - 0.12), quant, pos="left", size="scriptsize", color="muted")
        else:
            c.text((-0.1, y), "check", pos="left", size="footnotesize")
        if k < len(moves):
            c.arrow((W / 2, y - H / 2 - 0.02), (W / 2, y - GAP + H / 2 + 0.02))


@figure("f1-quantifier-game", size=(FULL, 1.95), panels=2, alt=ALT)
def games(a, b):
    game(a, [("Doubter", r"\forall x", "$x = 17$"), ("Prover", r"\exists y", "$y = -17$")],
         r"$17 + (-17) = 0$: Prover wins", True)
    a.caption = r"$\forall x \, \exists y, \; x + y = 0$"
    game(b, [("Prover", r"\exists y", "$y = 5$"), ("Doubter", r"\forall x", "$x = -4$")],
         r"$-4 + 5 = 1 \ne 0$: Doubter wins", False)
    b.caption = r"$\exists y \, \forall x, \; x + y = 0$"
