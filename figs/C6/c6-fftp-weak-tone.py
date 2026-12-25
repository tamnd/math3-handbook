"""C6, Chapter 3, fig:fftp-weak-tone. A tone of 440 Hz and one of 550 Hz that is 40 dB weaker, with two windows.

The program checks that the largest bin from 60 on is 70 with the Hann window and 60 with the rectangular window."""

import numpy as np

from _fftp import cosine, db, tone
from mhb.figlib import FULL, figure

N, F = 1024, 8000
P = 550 * N / F
assert abs(P - 70.4) < 1e-12
x = tone(N, 1, 440, F) + tone(N, 0.01, 550, F)


def levels(w):
    return db(2 / np.sum(w) * np.fft.rfft(x * w))


R, H = levels(cosine(N, 1)), levels(cosine(N, 0.5, 0.5))
assert 60 + int(np.argmax(H[60:])) == 70 and 60 + int(np.argmax(R[60:])) == 60
assert abs(H[70] + 40.8) < 0.05
LO, HI, LOW = 40, 90, -110
ALT = ("Level in decibels against the bin, 40 to 90. Hollow dots on a dashed line, for the rectangular window, fall slowly "
       "on both sides of the strong tone and show only a small step near bin 70. Filled dots on a solid line, for the "
       "Hann window, fall fast on both sides of the strong tone and have a second hill near bin 70, 40 decibels lower "
       "than the first.")


@figure("c6-fftp-weak-tone", size=(FULL, 2.7), aspect="auto", alt=ALT)
def weak_tone(c):
    c.axes(LO, HI, LOW, 0, xlabel=r"\text{bin}", ylabel=r"\text{dB}", origin=(LO - 0.8, LOW), zero="", over=1.0,
           xticks=range(LO, HI + 1, 10), yticks=range(-100, 1, 20))
    c.segment((P, LOW), (P, 0), color="ink", width=0.7, dash="dotted")
    ks = range(LO, HI + 1)
    c.polyline([(k, float(R[k])) for k in ks], color="ink", width=0.6, dash="dashed")
    c.polyline([(k, max(float(H[k]), LOW)) for k in ks], color="accent", width=0.8)
    for k in ks:
        c.point((k, float(R[k])), color="ink", hollow=True, r=1.5)
        if H[k] >= LOW:
            c.point((k, float(H[k])), color="accent", r=1.5)
    c.text((80, float(R[80]) + 4), "rectangular", pos="above", size="footnotesize")
    c.text((47.5, float(H[47]) - 4), "Hann", pos="right", size="footnotesize", color="accent")
