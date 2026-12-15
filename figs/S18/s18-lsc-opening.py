"""S18, Chapter 11, fig:lsc-opening (index.md).

A ladder of sounds. The level L in decibels is at the distance L/10, and the intensity 10^(-12) * 10^(L/10) W/m^2
is written under every 20 dB. Events: hearing threshold 0, whisper 30, talk 60, busy street 80, concert 110, jet at
30 m 130.
"""
import math

from mhb.figlib import FULL, figure

I = lambda L: 1e-12 * 10 ** (L / 10)
assert I(0) == 1e-12 and abs(I(60) - 1e-6) < 1e-18 and abs(I(130) - 10) < 1e-9
assert abs(10 * math.log10(I(130) / I(0)) - 130) < 1e-9
EVENTS = [(0, "threshold"), (30, "whisper"), (60, "talk"), (80, "busy street"), (110, "rock concert"),
          (130, "jet at 30 m")]


@figure("s18-lsc-opening", size=(FULL, 1.25), aspect="auto", alt="A horizontal scale of sound levels from 0 to 130 decibels with equal steps of 10. Above it, dots for the threshold of hearing at 0, a whisper at 30, talk at 60, a busy street at 80, a rock concert at 110 and a jet at 30 metres at 130. Under every 20 dB the intensity is written: 10 to the minus 12, 10 to the minus 10, and so on up to 10 to the 0 watts per square metre.")
def fig(c):
    c.path([(0, 0), (13, 0)], color="ink", width=0.6)
    for L in range(0, 140, 10):
        c.tick((L / 10, 0), length=5 if L % 20 == 0 else 3)
        c.label((L / 10, 0), str(L), pos="above", size="scriptsize", gap=3.5)
    for L in range(0, 140, 20):
        k = round(math.log10(I(L)))
        c.label((L / 10, 0), f"10^{{{k}}}", pos="below", size="scriptsize", color="muted", gap=3.5)
    for i, (L, name) in enumerate(EVENTS):
        y = 0.75 if i % 2 == 0 else 1.25
        c.segment((L / 10, 0.32), (L / 10, y - 0.08), color="light", width=0.4)
        c.point((L / 10, y), color="accent")
        c.text((L / 10, y), name, pos="above", size="scriptsize", color="accent")
    c.text((13.4, 0), "dB", pos="right", size="scriptsize")
    c.text((13.4, -0.45), "W/m$^2$", pos="right", size="scriptsize", color="muted")
    c.view(-0.4, 14.4, -0.7, 1.7)
