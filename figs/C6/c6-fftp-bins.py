"""C6, Chapter 3, fig:fftp-bins. A tone between two bins: the transform of the cut signal and its values at the bins.

1024 samples of cos(2 pi 440 n/8000). The program checks the position 56.32 and the values 0.840 and 0.395."""

import numpy as np

from _fftp import at, tone
from mhb.figlib import FULL, figure

N, F, NU = 1024, 8000, 440
P = NU * N / F
assert abs(P - 56.32) < 1e-12
x = tone(N, 1, NU, F)


def size(p):
    return 2 / N * np.abs(at(x, p))


assert abs(size(56)[0] - 0.840) < 5e-4 and abs(size(57)[0] - 0.395) < 5e-4
assert abs(2 / N * abs(np.fft.fft(x)[56]) - size(56)[0]) < 1e-12
LO, HI = 50, 63
ALT = ("Amplitude against the position in bins from 50 to 63. A thin curve has one high hill with the top 1 between the "
       "bins 56 and 57 and small hills on both sides. Dots on the curve at the whole bins: 0.84 at bin 56, 0.395 at bin "
       "57, and small values elsewhere. A dashed vertical line is at 56.32.")


@figure("c6-fftp-bins", size=(FULL, 2.3), aspect="auto", alt=ALT)
def bins(c):
    ks = range(LO, HI + 1)
    c.axes(LO, HI, 0, 1, xlabel=r"\text{bin}", ylabel="", origin=(LO - 0.4, 0), xticks=ks, yticks=[0, 0.5, 1], over=0.1,
           zero="")
    c.segment((P, 0), (P, 1.08), color="ink", width=0.6, dash="dashed")
    c.label((P, 1.08), r"440\ \text{Hz}", pos="above", size="footnotesize")
    s = np.linspace(LO - 0.3, HI, 900)
    c.polyline(list(zip(s.tolist(), size(s).tolist())), color="muted", width=0.7)
    for k in ks:
        v = float(size(k)[0])
        c.segment((k, 0), (k, v), color="accent", width=0.8)
        c.point((k, v), color="accent", r=2.0)
    c.label((56, float(size(56)[0])), "0.840", pos="left", size="footnotesize", gap=5)
    c.label((57, float(size(57)[0])), "0.395", pos="right", size="footnotesize", gap=5)
