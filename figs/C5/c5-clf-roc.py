"""C5, Chapter 5, fig:clf-roc. The ROC curves of four classifiers on the 169 test tumours (59 malignant, 110 benign),
fitted to the 400 training tumours with the 10 standardized mean measurements: LDA and QDA scored by the posterior
probability of malignancy, the logistic model by sigma(eta), and 15-NN by the share of malignant neighbours. Only the
corner with a false positive rate up to 0.4 and a true positive rate from 0.6 is drawn. The dots are the rules of the
table: posterior or share above 1/2. The program checks the table: the errors 9, 10, 12, 10, the sensitivities, the
specificities and the AUCs 0.9844, 0.9895, 0.9881, 0.9865, each by the trapezoid rule and by the pairs."""

import numpy as np

from _clf import Gaussian, auc_pairs, confusion, irls, knn, roc, sigmoid, design, trapezoid, tumours
from mhb.figlib import WIDE, figure

Xtr, ytr, Xte, yte, _ = tumours()
LDA, QDA = Gaussian(Xtr, ytr, 2, True), Gaussian(Xtr, ytr, 2, False)
BETA, _, _ = irls(Xtr, ytr)
KP, KF = knn(Xtr, ytr, 2, Xte, 15)
LG = sigmoid(design(Xte) @ BETA)
ROWS = [("LDA", LDA.posterior(Xte)[:, 1], LDA.predict(Xte), 9, 0.898, 0.973, 0.9844, "series1"),
        ("QDA", QDA.posterior(Xte)[:, 1], QDA.predict(Xte), 10, 0.915, 0.955, 0.9895, "series2"),
        ("logistic", LG, (LG > 0.5).astype(int), 12, 0.949, 0.918, 0.9881, "series3"),
        ("15-NN", KF, KP, 10, 0.949, 0.936, 0.9865, "series4")]
CURVES = []
for name, s, p, e, sens, spec, auc, col in ROWS:
    C = confusion(p, yte, 2)
    assert C[0, 1] + C[1, 0] == e, name
    assert (round(C[1, 1] / 59, 3), round(C[0, 0] / 110, 3)) == (sens, spec), name
    x, y = roc(s, yte)
    assert abs(trapezoid(x, y) - auc_pairs(s, yte)) < 1e-12 and round(auc_pairs(s, yte), 4) == auc, name
    CURVES.append((name, x, y, (1 - C[0, 0] / 110, C[1, 1] / 59), col))
assert len(np.unique(KF)) <= 16
assert np.array_equal(KP, (KF > 0.5).astype(int))


def corner(x, y):
    """The part of the step path with x <= 0.4 and y >= 0.6, cut at the edges of the window."""
    out = []
    for i in range(len(x) - 1):
        (a, b), (u, v) = (x[i], y[i]), (x[i + 1], y[i + 1])
        if b < 0.6 <= v:
            a, b = a + (u - a) * (0.6 - b) / (v - b), 0.6
        if a <= 0.4 < u:
            v = b + (v - b) * (0.4 - a) / (u - a)
            u = 0.4
        if b >= 0.6 and a <= 0.4:
            out += [(a, b), (u, v)]
    return out


ALT = ("Three step curves and one broken line in the corner of the ROC square with the false positive rate from 0 to "
       "0.4 across and the sensitivity from 0.6 to 1 up. All four climb close to the left edge and reach 0.9 before "
       "a false positive rate of 0.1. A dot on each curve marks the rule with the threshold one half: LDA at the "
       "lowest false positive rate, the logistic model at the highest.")


@figure("c5-clf-roc", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def roc_plot(c):
    c.axes(0, 0.4, 0.6, 1.0, xlabel="", ylabel="", xticks=[0, 0.1, 0.2, 0.3, 0.4], yticks=[0.6, 0.7, 0.8, 0.9, 1],
           origin=(0, 0.6), over=0.02, zero="", grid=True, bare=("x0.4",))
    c.text((0.42, 0.6), "false positive rate", pos="below left", size="footnotesize")
    c.text((0, 1.035), "sensitivity", pos="right", size="footnotesize")
    for name, x, y, dot, col in CURVES:
        c.path(corner(x, y), color=col, width=1.0)
    for name, x, y, dot, col in CURVES:
        c.point(dot, color=col, r=1.8)
    for i, (name, x, y, dot, col) in enumerate(CURVES):
        c.text((0.25, 0.78 - 0.04 * i), name, pos="right", size="footnotesize", color=col)
        c.segment((0.215, 0.78 - 0.04 * i), (0.245, 0.78 - 0.04 * i), color=col, width=1.0)
