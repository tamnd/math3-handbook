"""C6, Chapter 1, fig:ltis-responses. The gains of the three smoothers, as numbers and in decibels.

The program checks that the gain of the recursion at pi is 1/19 = -25.575 dB, and that the average of three
neighbors has the gain 1/3 = -9.54 dB at pi and 0 at 2 pi/3."""

import cmath
import math

from mhb.figlib import FULL, figure

from _ltis import Ax

GAINS = [
    (lambda w: abs(1 + 2 * math.cos(w)) / 3, "series1", "solid", r"\frac13, \frac13, \frac13"),
    (lambda w: (1 + math.cos(w)) / 2, "series2", "dashed", r"\frac14, \frac12, \frac14"),
    (lambda w: 0.1 / abs(1 - 0.9 * cmath.exp(-1j * w)), "series3", "dotted", r"\text{recursion}"),
]
PI = math.pi


def db(g):
    return 20 * math.log10(max(g, 1e-9))


assert abs(db(GAINS[2][0](PI)) + 25.575) < 5e-4
assert abs(db(GAINS[0][0](PI)) + 9.54) < 5e-3 and GAINS[0][0](2 * PI / 3) < 1e-12 and GAINS[1][0](PI) < 1e-12

ALT = ("Two plots of three gains for the frequencies from 0 to pi. All start at 1. The average of three neighbors "
       "falls to 0 at two thirds of pi and rises again to one third. The weights 1/4, 1/2, 1/4 fall steadily to 0 at "
       "pi. The recursion falls fast near 0 and then slowly to 1/19. In decibels the two zeros are deep dips and the "
       "recursion ends at -25.575.")
XT = [(PI / 2, r"\frac{\pi}{2}"), (2 * PI / 3, r"\frac{2\pi}{3}"), (PI, r"\pi")]
FLOOR = -40


@figure("c6-ltis-responses", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def responses(cs):
    a, b = cs
    for c in cs:
        c.view(-0.35, 2.45, -0.25, 1.75)
    ax = Ax(a, (0, PI), (0, 1), 2.1, 1.45, xticks=XT, yticks=[(0.5, "0.5"), (1, "1")], xlabel=r"\omega")
    for g, col, dash, _ in GAINS:
        ax.curve([(PI * i / 300, g(PI * i / 300)) for i in range(301)], color=col, dash=dash, width=1.1)
    a.label(ax(2.75, 0.34), GAINS[0][3], pos="above", color="series1", size="scriptsize", gap=3)
    a.label(ax(1.72, 0.46), GAINS[1][3], pos="right", color="series2", size="scriptsize", gap=3)
    a.label(ax(0.45, 0.25), GAINS[2][3], pos="right", color="series3", size="scriptsize", gap=2)
    a.caption = r"$\lvert \hat h(\omega) \rvert$"
    ax = Ax(b, (0, PI), (FLOOR, 0), 2.1, 1.45, xticks=[(x, "") for x, _ in XT], origin=(0, 0),
            yticks=[(-40, "-40"), (-30, ""), (-20, "-20"), (-10, ""), (0, "0")], xlabel=r"\omega")
    for x, s in XT:
        b.label((ax(x, 0)[0], 1.45), s, pos="above", size="scriptsize", gap=3)
    for g, col, dash, _ in GAINS:
        part = []
        for i in range(2001):
            w = PI * i / 2000
            if db(g(w)) >= FLOOR:
                part.append((w, db(g(w))))
            elif part:
                ax.curve(part, color=col, dash=dash, width=1.1)
                part = []
        if part:
            ax.curve(part, color=col, dash=dash, width=1.1)
    b.point(ax(PI, db(1 / 19)), color="series3", r=1.6)
    b.label(ax(PI, db(1 / 19)), "-25.575", pos="below", color="series3", size="scriptsize", gap=4)
    b.caption = r"$20 \log_{10} \lvert \hat h(\omega) \rvert$ in dB"
