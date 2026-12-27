"""F13, Chapter 10, fig:soar-five. The five systems as steps, each with a theorem and its ordinal.
"""

from mhb.figlib import FULL, figure, tint

FIVE = [(r"\mathsf{RCA}_0", ("base theory",), r"\omega^\omega"),
        (r"\mathsf{WKL}_0", ("Heine and", "Borel"), r"\omega^\omega"),
        (r"\mathsf{ACA}_0", ("limits of rising", "sequences"), r"\varepsilon_0"),
        (r"\mathsf{ATR}_0", ("comparing two", "well-orders"), r"\Gamma_0"),
        (r"\Pi^1_1\text{-}\mathsf{CA}_0", ("divisible part", "of a group"), r"\psi_0(\Omega_\omega)")]
assert len(FIVE) == 5 and [i for i in range(4) if FIVE[i][2] == FIVE[i + 1][2]] == [0]   # only the first two ordinals agree

HI = 2.9
ALT = ("Five steps that rise from left to right. On each step stands the name of a theory, and at the foot is its ordinal. "
       "Each step after the first contains a theorem that is equivalent to the new axiom. RCA zero is the base theory with the ordinal omega to the omega. WKL zero has the theorem of Heine and Borel and the same ordinal. "
       "ACA zero has the limits of rising sequences and epsilon zero. ATR zero has the comparison of two well-orders and Gamma zero. "
       "The highest step is Pi one one CA zero, with the divisible part of a group and the ordinal psi zero of Omega omega.")


@figure("f13-soar-five", size=(FULL, HI), alt=ALT)
def five(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    left, w, base = 0.95, (W - 1.0) / 5, 0.1
    c.text((0.0, base + 0.42), "ordinal", pos="right", size="footnotesize", color="muted", gap=0)
    for i, (name, words, o) in enumerate(FIVE):
        x0, x1, y = left + w * i, left + w * (i + 1), base + 2.25 + 0.95 * i
        x = (x0 + x1) / 2
        c.polygon([(x0, base), (x1, base), (x1, y), (x0, y)], color="ink", width=0.7, fill=tint("accent", 0.95 - 0.09 * i))
        c.label((x, y + 0.32), name, pos="center")
        for k, t in enumerate(words):
            c.text((x, y - 0.38 - 0.4 * k), t, size="footnotesize")
        c.label((x, base + 0.42), o, pos="center", size="small")
    c.segment((left, base + 0.85), (left + 5 * w, base + 0.85), color="muted", width=0.5)
