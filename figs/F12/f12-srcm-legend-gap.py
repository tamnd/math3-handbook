"""F12, Chapter 1, fig:srcm-legend-gap. For each legend of the table of Section 1.6, a bar from the event to the
oldest source of the story, in years. The years come from opened sources: Pythagoras about 572-497 BCE and Iamblichus
in the first half of the fourth century CE (Heath 1921, vol. I, pp. 67 and 113); Archimedes died 212 BCE (Heath 1921,
vol. I, p. 354); Vitruvius wrote in the first century BCE, in the time of Augustus (Heath 1921, vol. I, p. 144;
Morgan 1914, p. iv); the letter of Galois was written on the eve of his death in May 1832 and printed in September
1832 (Liouville 1846, pp. 381 and 383). Iamblichus stands at 325 CE, the middle of the first half of the century, and Vitruvius at 25 BCE, in the time of
Augustus."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def gap(event, source):
    """Years from event to source, with BCE years negative and no year 0."""
    g = source - event
    return g - 1 if event < 0 < source else g


# (story, event year, source year, words at the end of the bar)
ROWS = [
    ("Hippasus drowned", -497, 325, "about 800 years"),
    ("Pythagoras: a sacrifice", -497, -25, "about 470 years"),
    ("Archimedes: eureka", -212, -25, "about 200 years"),
    ("Galois: the last night", 1832, 1832, "months"),
]
G = [gap(e, s) for _, e, s, _ in ROWS]
assert G[0] == 821 and round(G[0], -2) == 800
assert G[1] == 472 and round(G[1], -1) == 470
assert G[2] == 187 and round(G[2], -2) == 200
assert G[3] == 0

U = 260.0  # years per unit
STEP = 0.42

ALT = ("Four horizontal bars on an axis of years from 0 to 900. Hippasus drowned: a bar of about 800 years. Pythagoras and "
       "a sacrifice: about 470 years. Archimedes and eureka: about 200 years. Galois and the last night: a dot at 0, "
       "since the letter was printed within months.")


@figure("f12-srcm-legend-gap", size=(4.6, 1.9), aspect="equal", alt=ALT)
def draw(c):
    n = len(ROWS)
    c.segment((0, -0.3), (900 / U, -0.3), color="ink", width=style.AXIS)
    for t in range(0, 901, 100):
        c.tick((t / U, -0.3))
        if t % 300 == 0:
            c.label((t / U, -0.3), str(t), pos="below", size="footnotesize")
    c.label((900 / U, -0.3), "years", pos="right", size="footnotesize", math=False)
    for i, ((story, _, _, words), g) in enumerate(zip(ROWS, G)):
        y = (n - 1 - i) * STEP
        c.label((0, y), story, pos="left", size="footnotesize", math=False, gap=4.0)
        if g > 0:
            c.segment((0, y), (g / U, y), color="series2", width=4.0)
        c.point((0, y), color="series1", r=2.0)
        c.label(((g / U) if g else 0.0, y), words, pos="right", size="footnotesize", math=False, gap=4.0)
