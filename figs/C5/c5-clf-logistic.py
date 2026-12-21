"""C5, Chapter 5, fig:clf-logistic. The logistic model fitted by IRLS to the 10 mean measurements of the 400 training
tumours, standardized. The curve is sigma(eta) against the linear predictor eta = x^T beta; the ticks are the 169
test tumours at their eta, malignant at the top and benign at the bottom. The rule eta > 0 calls 9 benign tumours
malignant and 3 malignant tumours benign, 12 errors; it makes 24 errors on the training tumours. The axis stops at
eta = 15, and the program counts the malignant tumours beyond it. The program checks these numbers and the
coefficients of the text."""

import numpy as np

from _clf import confusion, design, irls, sigmoid, tumours
from mhb.figlib import WIDE, figure

Xtr, ytr, Xte, yte, NAMES = tumours()
BETA, LS, GS = irls(Xtr, ytr)
assert len(LS) == 11 and GS[-1] < 1e-10 and round(LS[-1], 4) == -54.0822
assert np.allclose(BETA[[0, 1, 2, 3, 4, 8]], [0.96, -11.76, 1.61, 5.36, 12.95, 2.03], atol=0.005)
ETA = design(Xte) @ BETA
CM = confusion((ETA > 0).astype(int), yte, 2)
assert CM[0, 1] == 9 and CM[1, 0] == 3
assert int(((design(Xtr) @ BETA > 0).astype(int) != ytr).sum()) == 24
LO, HI = -12, 15
assert ETA.min() > LO
FAR = int((ETA > HI).sum())
assert FAR == 14 and np.all(yte[ETA > HI] == 1)

ALT = ("An S-shaped curve rising from 0 on the left to 1 on the right, crossing 0.5 at eta = 0 on the vertical axis. "
       "Short ticks along the bottom at height 0 mark the benign test tumours, mostly left of 0, and ticks "
       "along the top at height 1 mark the malignant ones, mostly right of 0. Nine benign ticks lie right of the "
       "axis and three malignant ticks left of it.")


@figure("c5-clf-logistic", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def logistic(c):
    c.axes(LO, HI, 0, 1.1, xlabel=r"\eta", ylabel="", xticks=[-10, -5, 5, 10, 15], yticks=[0.5, 1],
           origin=(0, 0), over=0.6, halo=("y0.5", "y1", "x-10", "x-5"))
    c.path([(LO, 1), (HI, 1)], color="light", width=0.4)
    xs = np.linspace(LO, HI, 300)
    c.curve(list(zip(xs, sigmoid(xs))), color="ink")
    for e, y in zip(ETA, yte):
        if e > HI:
            continue
        if y == 1:
            c.segment((e, 1.04), (e, 1.1), color="series1", width=0.4)
        else:
            c.segment((e, 0.0), (e, -0.06), color="series2", width=0.4)
    c.label((-6, sigmoid(-6)), r"\sigma(\eta)", pos="above", size="footnotesize")
    c.text((LO, 1.07), "malignant", pos="left", size="footnotesize", color="series1")
    c.text((LO, -0.03), "benign", pos="left", size="footnotesize", color="series2")
    c.text((HI, 1.07), f"{FAR} beyond", pos="right", size="footnotesize", color="series1")
