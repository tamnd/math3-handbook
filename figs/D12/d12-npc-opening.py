"""D12, Chapter 11, fig:npc-opening. The time of n^3, 2^n and n! steps at 10^9 steps per second.

The program computes, for n = 1, ..., 60, the time t = s / 10^9 seconds of s = n^3, 2^n and n! steps, and plots
log10 t against n, cut off at 10^12 seconds. It checks the values that the text quotes: at n = 60 the cubic takes
2.16 * 10^-4 seconds and 2^60 steps take more than 36 years; 20! steps take more than 77 years.
"""

import math

from mhb.figlib import FULL, figure, style

RATE = 1e9
YEAR = 365.25 * 24 * 3600
TOP = 12


def log_time(steps):
    return math.log10(steps) - math.log10(RATE)


assert abs(60 ** 3 / RATE - 2.16e-4) < 1e-9
assert 36 < 2 ** 60 / RATE / YEAR < 37
assert 77 < math.factorial(20) / RATE / YEAR < 78

CURVES = {
    "n^3": [(n, log_time(n ** 3)) for n in range(1, 61)],
    "2^n": [(n, log_time(2 ** n)) for n in range(1, 61) if log_time(2 ** n) <= TOP],
    "n!": [(n, log_time(math.factorial(n))) for n in range(1, 61) if log_time(math.factorial(n)) <= TOP],
}
assert CURVES["2^n"][-1][0] == 60 and CURVES["n!"][-1][0] == 21

ALT = ("A plot of the time in seconds, on a logarithmic axis from 10^-9 to 10^12, against n from 0 to 60, for "
       "n^3, 2^n and n! steps at 10^9 steps per second. The cubic stays below a millisecond. The curve 2^n passes "
       "one second near n = 30 and one year near n = 55. The curve n! passes one second at n = 13 and one year at "
       "n = 19. Dashed lines mark one second and one year.")

SX = 0.075  # x units per n
SY = 0.12   # y units per decade, from 10^-9


def P(n, ly):
    return (n * SX, (ly + 9) * SY)


@figure("d12-npc-opening", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 60 * SX, 0, (TOP + 9) * SY, xlabel="n", ylabel="", xticks=[n * SX for n in range(0, 61, 10)],
           xticklabels=[str(n) for n in range(0, 61, 10)], yticks=[(e + 9) * SY for e in range(-9, TOP + 1, 3)],
           yticklabels=[f"10^{{{e}}}" for e in range(-9, TOP + 1, 3)], grid=True, zero="")
    for name, pts in CURVES.items():
        color = "accent" if name == "2^n" else "ink"
        c.curve([P(n, y) for n, y in pts], color=color,
                width=style.CURVE if name == "2^n" else style.CTRL, dash="dashed" if name == "n!" else "solid")
    for ly, word in ((0.0, "1 second"), (math.log10(YEAR), "1 year")):
        c.segment(P(0, ly), P(60, ly), color="muted", width=style.CTRL, dash="dotted")
        c.text(P(45, ly), word, pos="above", size="scriptsize", color="muted")
    c.label(P(60, CURVES["n^3"][-1][1]), "n^3", pos="above left", size="footnotesize")
    c.label(P(*CURVES["2^n"][-1]), "2^n", pos="left", size="footnotesize", color="accent", gap=4)
    c.label(P(*CURVES["n!"][-1]), "n!", pos="right", size="footnotesize")
    c.text(P(0, TOP + 2.6), "seconds", pos="right", size="footnotesize")
