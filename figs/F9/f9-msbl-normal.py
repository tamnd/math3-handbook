"""F9, Chapter 10, fig:msbl-normal. A function below the identity is constant on a large set."""

from mhb.figlib import FULL, figure

GAMMA = 2.0
VALUES = {1: 0.5, 2: 1.2, 3: GAMMA, 4: GAMMA, 5: 3.4, 6: GAMMA, 7: GAMMA, 8: GAMMA, 9: 5.6, 10: GAMMA, 11: GAMMA,
          12: 1.0, 13: GAMMA, 14: GAMMA, 15: GAMMA}
LARGE = [a for a, v in VALUES.items() if v == GAMMA]
END = 16.0
assert all(v < a for a, v in VALUES.items()) and len(LARGE) == 10

ALT = ("Two axes and a dashed diagonal line. Fifteen dots show the values f(alpha), and all of them are below the diagonal. "
       "Ten of the dots are on one horizontal line at the height gamma. The ten points below them on the horizontal "
       "axis have thick marks. The other five dots are at other heights.")


@figure("f9-msbl-normal", size=(FULL * 0.62, 2.3), alt=ALT)
def normal(c):
    s = 0.5
    c.arrow((0, 0), (END, 0), color="ink", width=0.8)
    c.arrow((0, 0), (0, 9.0), color="ink", width=0.8)
    c.segment((0, 0), (8.4, 8.4), color="muted", width=0.7, dash="dashed")
    c.label((8.4, 8.4), r"f(\alpha) = \alpha", pos="right", size="footnotesize", color="muted", gap=4)
    c.segment((0, GAMMA), (END - s, GAMMA), color="accent", width=0.7)
    c.label((0, GAMMA), r"\gamma", pos="left", size="footnotesize", gap=4)
    for a, v in VALUES.items():
        on = a in LARGE
        c.point((a, v), color="accent" if on else "ink", r=2.1 if on else 1.7)
        if on:
            c.segment((a, -0.35), (a, 0.35), color="accent", width=2.0)
        else:
            c.segment((a, -0.2), (a, 0.2), color="muted", width=0.6)
    c.label((END, 0), r"\alpha", pos="right", size="footnotesize", gap=3)
    c.label((0, 9.0), r"f(\alpha)", pos="above", size="footnotesize", gap=3)
