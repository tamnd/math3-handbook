"""S21, Chapter 10, fig:bay-update (04-bay-update.md).

The probability of the illness after 0, 1, 2 and 3 positive results, for base rate 1%, sensitivity 90% and
specificity 95%. Each positive result multiplies the odds by the likelihood ratio 18: the odds go 1/99, 2/11,
36/11, 648/11, and the probabilities 1/100, 2/13, 36/47, 648/659.
"""
from fractions import Fraction as F

from mhb.figlib import WIDE, figure, tint

LR = F(9, 10) / F(1, 20)
odds = [F(1, 99)]
for _ in range(3):
    odds.append(odds[-1] * LR)
probs = [o / (1 + o) for o in odds]
assert LR == 18 and probs == [F(1, 100), F(2, 13), F(36, 47), F(648, 659)]
LABELS = ["0.01", "0.15", "0.77", "0.98"]
assert all(abs(float(p) - float(s)) < 0.005 for p, s in zip(probs, LABELS))


@figure("s21-bay-update", size=(WIDE, 2.0), aspect="auto", alt="A bar chart with four bars, for 0, 1, 2 and 3 positive results. The heights are 0.01, 0.15, 0.77 and 0.98.")
def update(c):
    c.axes(-0.6, 3.6, 0, 1, xlabel="", ylabel="", xticks=[0, 1, 2, 3], yticks=[0.5, 1], grid=True,
           origin=(-0.6, 0), zero="0", over=0.08)
    for k, p in enumerate(probs):
        h = float(p)
        c.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], fill=tint("accent", 0.5), color=None)
        c.label((k, h), LABELS[k], pos="above", size="footnotesize")
    c.text((1.5, -0.25), "number of positive results", pos="center", size="footnotesize")
