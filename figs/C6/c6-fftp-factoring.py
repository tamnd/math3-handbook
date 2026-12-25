"""C6, Chapter 3, fig:fftp-factoring. The indices of one step of the algorithm of Cooley and Tukey for 12 = 3 * 4.

The program computes the transform of a vector by the three steps of the figure and compares it with numpy."""

import numpy as np

from mhb.figlib import FULL, figure

N1, N2 = 3, 4
N = N1 * N2
TIME = [[a + N1 * b for b in range(N2)] for a in range(N1)]
EXP = [[a * b for b in range(N2)] for a in range(N1)]
BIN = [[b + N2 * a for b in range(N2)] for a in range(N1)]
x = np.arange(N) ** 2 + 1j * np.arange(N)
rows = np.fft.fft(x[np.array(TIME)], axis=1) * np.exp(-2j * np.pi * np.array(EXP) / N)
X = np.zeros(N, complex)
X[np.array(BIN)] = np.fft.fft(rows, axis=0)
assert np.allclose(X, np.fft.fft(x))
ALT = ("Three tables with 3 rows and 4 columns, joined by arrows. Left, the time indices, down the columns: 0, 1, 2, then "
       "3, 4, 5, and so on. Middle, the exponents: a row of zeros, the row 0, 1, 2, 3 and the row 0, 2, 4, 6. Right, the "
       "bins, along the rows: 0 to 3, 4 to 7, 8 to 11.")


@figure("c6-fftp-factoring", size=(FULL * 0.95, 1.75), aspect="equal", alt=ALT)
def factoring(c):
    step = N2 + 2.6
    for t, (table, name, r, s) in enumerate(((TIME, "n", "n_1", "n_2"), (EXP, r"n_1 k_2", "n_1", "k_2"),
                                             (BIN, "k", "k_1", "k_2"))):
        left = t * step
        for a in range(N1):
            for b in range(N2):
                p, q = left + b, -a
                c.path([(p, q), (p + 1, q), (p + 1, q - 1), (p, q - 1)], closed=True, color="muted", width=0.5,
                       fill="accent" if a == 1 and t < 2 or t == 2 and b == 1 else None,
                       **({"opacity": 0.18} if a == 1 and t < 2 or t == 2 and b == 1 else {}))
                c.label((p + 0.5, q - 0.5), str(table[a][b]), pos="center", size="footnotesize")
            c.label((left - 0.05, -a - 0.5), str(a), pos="left", size="scriptsize", color="muted")
        for b in range(N2):
            c.label((left + b + 0.5, 0.02), str(b), pos="above", size="scriptsize", color="muted")
        c.label((left - 0.35, 0.15), r + r"\backslash " + s, pos="above", size="scriptsize", color="muted")
        c.label((left + N2 / 2, -N1 - 0.1), name, pos="below", size="footnotesize")
        if t < 2:
            c.arrow((left + N2 + 0.3, -N1 / 2), (left + step - 0.65, -N1 / 2), width=0.7)
