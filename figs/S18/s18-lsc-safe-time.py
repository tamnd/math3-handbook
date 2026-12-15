"""S18, Chapter 11, fig:lsc-safe-time (02-lsc-decibels.md).

The daily time of safe listening: 8 hours at 85 dB, halved for each 3 dB more: 4, 2, 1, 0.5, 0.25 hours at
88, 91, 94, 97, 100 dB.
"""
from mhb.figlib import FULL, figure

LEVELS = [85, 88, 91, 94, 97, 100]
HOURS = [8 / 2 ** ((L - 85) / 3) for L in LEVELS]
assert HOURS == [8, 4, 2, 1, 0.5, 0.25]


@figure("s18-lsc-safe-time", size=(FULL, 1.3), aspect="auto", alt="Six bars. At 85 dB the bar is 8 hours high, at 88 dB 4 hours, at 91 dB 2 hours, at 94 dB 1 hour, at 97 dB half an hour and at 100 dB a quarter of an hour. Each bar is half of the one before.")
def fig(c):
    c.axes(0, 6, 0, 8, xlabel="", ylabel="\\text{hours}", xticks=(), yticks=[2, 4, 6, 8], zero="0", over=0.4)
    for i, (L, h) in enumerate(zip(LEVELS, HOURS)):
        x = i + 0.5
        c.region([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, h), (x - 0.3, h)], color="accent", k=0.7, edge="accent")
        c.label((x, h), f"{h:g}", pos="above", size="scriptsize", gap=2)
        c.label((x, 0), f"{L}", pos="below", size="scriptsize", gap=3)
    c.text((6.4, -0.6), "dB", pos="right", size="scriptsize")
    c.view(-0.8, 7.2, -1.2, 9.2)
