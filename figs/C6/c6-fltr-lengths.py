"""C6, Chapter 4, fig:fltr-lengths. The attenuation of three designs against the number of taps.

The bands end at 0.45 pi and start at 0.55 pi. For the window the shape beta comes from the rule of Kaiser for the
attenuation 8 + 2.285 M 0.1 pi. The program asserts the values with 33 and 67 taps."""

from mhb.figlib import FULL, figure

from _fltr import PI, attenuation, db, exchange, kaiser, kaiser_beta, least_squares
from _ltis import Ax

KS = range(7, 42, 2)
EQ = {k: -db(exchange(k)[1]) for k in KS}
LS = {k: attenuation(least_squares(k)) for k in KS}
KA = {k: attenuation(kaiser(2 * k, kaiser_beta(8 + 2.285 * 2 * k * 0.1 * PI), PI / 2)) for k in KS}
assert abs(EQ[33] - 60.99) < 5e-3 and abs(LS[33] - 49.80) < 5e-3 and abs(EQ[15] - 33.44) < 5e-3
assert abs(KA[37] - 59.6) < 0.1, KA[37]
assert all(EQ[k] > KA[k] and EQ[k] > LS[k] for k in KS)

ALT = ("A plot of the attenuation in decibels from 0 to 80 against the number of taps from 15 to 83. The three designs "
       "give nearly straight rows of points. The exchange method is highest and reaches 60 decibels with 67 taps, the "
       "window needs 77 taps, and least squares needs 83.")


@figure("c6-fltr-lengths", size=(FULL * 0.72, 2.5), aspect="auto", alt=ALT)
def lengths(c):
    c.view(-0.45, 3.3, -0.35, 2.05)
    ax = Ax(c, (10, 88), (0, 80), 3.0, 1.85, xticks=[(k, str(k)) for k in (20, 40, 60, 80)], origin=(10, 0),
            yticks=[(k, str(k)) for k in (20, 40, 60, 80)], xlabel="taps", ylabel="dB")
    c.construction(ax(10, 60), ax(88, 60))
    for data, col, dash, name, at in ((EQ, "accent", "solid", r"\text{exchange}", 27), (KA, "series2", "dashed", "", 0),
                                      (LS, "series3", "dotted", "", 0)):
        pts = [(2 * k + 1, data[k]) for k in KS]
        c.polyline([ax(*p) for p in pts], color=col, dash=dash, width=1.0)
        for p in pts:
            c.point(ax(*p), color=col, r=1.3)
    c.label(ax(55, EQ[27]), r"\text{exchange}", pos="left", color="accent", size="scriptsize", gap=5)
    c.label(ax(47, KA[23]), r"\text{window}", pos="right", color="series2", size="scriptsize", gap=8)
    c.label(ax(71, LS[35]), r"\text{least squares}", pos="below", color="series3", size="scriptsize", gap=9)
