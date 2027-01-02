"""C21, Chapter 5, fig:exgm-information-sets. The card game of ex:exgm-card-game.

Chance deals player 1 a high card H or a low card L with the probability 1/2 each. Player 1 sees the card and checks
or bets. A check pays 1 to player 1 with H and -1 with L. After a bet, player 2, who does not see the card, folds,
and player 1 gets 1, or calls, and player 1 gets 2 with H and -2 with L. The dashed line joins the two histories
(H, bet) and (L, bet) of the one information set of player 2. The program computes from the tree the expected payoff
of player 1 when she bets with H, bets with L with the probability p and player 2 calls with the probability q, and
checks the text: it is (q + 2p - 3pq)/2, it is 1/3 for p = 1/3 and every q and for q = 2/3 and every p, and with
q = 2/3 a bet with H gives 5/3 > 1.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

PAY = {("H", "check"): 1, ("H", "bet", "fold"): 1, ("H", "bet", "call"): 2,
       ("L", "check"): -1, ("L", "bet", "fold"): 1, ("L", "bet", "call"): -2}


def bet_value(card, q):
    return (1 - q) * PAY[card, "bet", "fold"] + q * PAY[card, "bet", "call"]


def payoff(p, q):
    """The expected payoff of player 1 when she bets with H, bets with L with the probability p, and player 2 calls
    with the probability q."""
    low = p * bet_value("L", q) + (1 - p) * PAY["L", "check"]
    return Fr(1, 2) * bet_value("H", q) + Fr(1, 2) * low


GRID = [Fr(k, 6) for k in range(7)]
assert all(payoff(p, q) == (q + 2 * p - 3 * p * q) / 2 for p in GRID for q in GRID)
assert all(payoff(Fr(1, 3), q) == Fr(1, 3) for q in GRID)
assert all(payoff(p, Fr(2, 3)) == Fr(1, 3) for p in GRID)
assert bet_value("H", Fr(2, 3)) == Fr(5, 3) > PAY["H", "check"]

POS = {(): (0.0, 3.0), ("H",): (-1.8, 2.0), ("L",): (1.8, 2.0), ("H", "check"): (-2.6, 1.0),
       ("H", "bet"): (-0.8, 1.0), ("L", "bet"): (0.8, 1.0), ("L", "check"): (2.6, 1.0),
       ("H", "bet", "fold"): (-1.25, 0.0), ("H", "bet", "call"): (-0.35, 0.0), ("L", "bet", "fold"): (0.35, 0.0),
       ("L", "bet", "call"): (1.25, 0.0)}
TEX = {"H": r"\mathsf{H}, \tfrac12", "L": r"\mathsf{L}, \tfrac12", "check": r"\mathrm{check}",
       "bet": r"\mathrm{bet}", "fold": r"\mathrm{fold}", "call": r"\mathrm{call}"}

ALT = ("A game tree. At the top chance deals H or L with the probability one half each. At each of the two nodes "
       "of player 1 she checks or bets. A check gives 1 after H and minus 1 after L. The two nodes after a bet are "
       "joined by a dashed line marked 2. At each of them player 2 folds, which gives 1, or calls, which gives 2 "
       "after H and minus 2 after L.")


@figure("c21-exgm-information-sets", size=(3.75, 2.3), aspect="auto", alt=ALT)
def information_sets(p):
    p.view(-3.05, 3.05, -0.4, 3.35)
    for path, (x, y) in POS.items():
        if path:
            a = POS[path[:-1]]
            p.segment(a, (x, y), color="ink", width=0.8)
            side = "left" if x < a[0] else "right"
            p.label(((a[0] + x) / 2, (a[1] + y) / 2), TEX[path[-1]], pos="above " + side, gap=1.5,
                    size="footnotesize" if len(path) == 3 else "")
    p.point(POS[()])
    p.label(POS[()], "c", pos="above", gap=3)
    for card, side in (("H", "left"), ("L", "right")):
        p.point(POS[(card,)])
        p.label(POS[(card,)], "1", pos=side, gap=4)
        p.point(POS[(card, "bet")])
    p.segment(POS[("H", "bet")], POS[("L", "bet")], color="ink", width=0.8, dash="dashed")
    p.label((0, 1), "2", pos="above", gap=3)
    for path, pay in PAY.items():
        p.label(POS[path], str(pay), pos="below", gap=3)
