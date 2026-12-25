"""N12, Chapter 12, fig:scat-resonance. The transmission probability of two point barriers.

eq:scat-two-barriers gives t(k) = (2ik)^2/((2ik - alpha)^2 - alpha^2 e^{2ikd}). The curve shows |t|^2 against k in
(0, 10] for alpha = 20 and d = 1, computed on 20000 points and drawn on every fifth. The program checks that the
three highest peaks lie within 0.02 of Re k_n for the poles k_1, k_2, k_3 of ex:scat-two-barriers, that their
heights are above 0.99, and that their widths at half height grow with n and are within 10 percent of 2 |Im k_n|.
"""

import numpy as np

from mhb.figlib import FULL, figure

ALPHA, D = 20.0, 1.0
K = np.linspace(0.0005, 10, 20000)
T2 = np.abs((2j * K) ** 2 / ((2j * K - ALPHA) ** 2 - ALPHA ** 2 * np.exp(2j * K * D))) ** 2
POLES = (2.8619 - 0.0360j, 5.7552 - 0.1330j, 8.6956 - 0.2664j)
WIDTHS = []
for z in POLES:
    win = np.abs(K - z.real) < 1.2
    i = int(np.argmax(np.where(win, T2, 0)))
    assert abs(K[i] - z.real) < 0.02, (K[i], z)
    assert T2[i] > 0.99, T2[i]
    lo = i
    while T2[lo] > T2[i] / 2:
        lo -= 1
    hi = i
    while T2[hi] > T2[i] / 2:
        hi += 1
    w = float(K[hi] - K[lo])
    assert abs(w / (2 * abs(z.imag)) - 1) < 0.1, (w, z)
    WIDTHS.append(w)
assert WIDTHS[0] < WIDTHS[1] < WIDTHS[2]

ALT = ("Against k from 0 to 10, the curve |t|^2 is near 0 except for three peaks of height 1 near k = 2.86, 5.76 "
       "and 8.71, labelled Re k_1, Re k_2 and Re k_3. The first peak is very narrow, of width about %.2f at half "
       "height, the second wider, about %.2f, and the third wider still, about %.2f. The low level between the "
       "peaks rises slowly with k, to about %.2f between the second and third peaks and %.2f at k = 10."
       % (WIDTHS[0], WIDTHS[1], WIDTHS[2], float(T2[(K > 6) & (K < 8)].min()), float(T2[-1])))


@figure("n12-scat-resonance", size=(FULL, 2.0), aspect="auto", alt=ALT)
def resonance(a):
    a.axes(0, 10, 0, 1.1, xlabel="k", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0.5, 1], over=0.08)
    a.curve(list(zip(K[::5].tolist(), T2[::5].tolist())), color="series1")
    for n, z in enumerate(POLES, 1):
        a.label((z.real, 1.0), f"\\operatorname{{Re}} k_{n}", pos="above", size="scriptsize")
