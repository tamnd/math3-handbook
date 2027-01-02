"""C21, Chapter 5, fig:exgm-rubinstein. The offers of Rubinstein's bargaining game for delta_1 = 0.9, delta_2 = 0.8.

Player 1 proposes in the even periods and player 2 in the odd periods. On the equilibrium strategies player 1 always
proposes (x_1^*, 1 - x_1^*) and player 2 always proposes (1 - x_2^*, x_2^*), with x_1^* = (1 - delta_2)/(1 -
delta_1 delta_2) and x_2^* = (1 - delta_1)/(1 - delta_1 delta_2). In period t a share s of the dollar is worth s
delta_i^t to player i in the units of period 0. For each period t from 0 to 5 the left bar is the worth of player 1's
share and the right bar the worth of player 2's share. The program checks the numbers of ex:exgm-rubinstein-numbers:
x_1^* = 5/7 and x_2^* = 5/14, player 2 is indifferent in period 0 since 1 - x_1^* = delta_2 x_2^* = 2/7, and player 1
is indifferent in period 1 since 1 - x_2^* = delta_1 x_1^* = 9/14.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

D1, D2 = Fr(9, 10), Fr(8, 10)
X1 = (1 - D2) / (1 - D1 * D2)
X2 = (1 - D1) / (1 - D1 * D2)
assert (X1, X2) == (Fr(5, 7), Fr(5, 14))
assert 1 - X1 == D2 * X2 == Fr(2, 7)
assert 1 - X2 == D1 * X1 == Fr(9, 14)

T = 6
BARS = []
for t in range(T):
    share = (X1, 1 - X1) if t % 2 == 0 else (1 - X2, X2)
    BARS.append((share[0] * D1 ** t, share[1] * D2 ** t))
assert BARS[0] == (Fr(5, 7), Fr(2, 7)) and BARS[1] == (Fr(9, 14) * D1, Fr(5, 14) * D2)

W = 0.32
ALT = ("A bar chart with two bars for each period t from 0 to 5. The left bar is the worth to player 1 of the share "
       "that she gets in the proposal of that period, and the right bar the worth to player 2 of the share that "
       "player 2 gets. In period 0 the bars are about 0.71 and 0.29. All bars shrink with t: the bars of player 1 "
       "by the factor 0.9 per period and the bars of player 2 by 0.8 per period, with the proposals of player 1 "
       "in the even periods and of player 2 in the odd periods.")


@figure("c21-exgm-rubinstein", size=(4.0, 2.1), aspect="auto", alt=ALT)
def rubinstein(p):
    p.view(-0.75, 6.6, -0.22, 1.12)
    p.axes(-0.5, 5.9, 0, 0.9, xlabel="t", ylabel="", xticks=[], yticks=[0.25, 0.5, 0.75],
           yticklabels=["0.25", "0.5", "0.75"], origin=(-0.5, 0), over=0.1)
    for t, (a, b) in enumerate(BARS):
        a, b = float(a), float(b)
        p.region([(t - W, 0), (t, 0), (t, a), (t - W, a)], color="accent", k=0.45, edge="accent", width=0.5)
        p.region([(t, 0), (t + W, 0), (t + W, b), (t, b)], color="ink", k=0.8, edge="ink", width=0.5)
        p.label((t, 0), str(t), pos="below", gap=3)
    for k, (color, shade, words) in enumerate((("accent", 0.45, "player 1"), ("ink", 0.8, "player 2"))):
        y = 0.97 - 0.13 * k
        p.region([(4.2, y - 0.035), (4.35, y - 0.035), (4.35, y + 0.035), (4.2, y + 0.035)], color=color, k=shade,
                 edge=color, width=0.5)
        p.text((4.4, y), words, pos="right", size="footnotesize")
