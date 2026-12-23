"""S2, Chapter 7, fig:est-near. Where the answer and the estimates of 468 + 357 lie on a number line from 800 to 910: the answer 825 (below the line), the estimate 830 from the nearest tens and the estimate 900 from the nearest hundreds (above the line).

Method: line_with_ticks() of the kit with a tick at each ten and a number at 800, 850 and 900; the answer is an ink dot, the estimates are accent dots. The code checks the two estimates and that 830 is at most 10 from 825.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, line_with_ticks

SCALE = 0.042


ALT = ("A number line from 800 to beyond 900, with a tick at each ten and the numbers 800, 850 and 900. A dark dot "
       "at 825 has its number below the line; coloured dots at 830 and at 900 have their numbers above.")


@figure("s2-est-near", size=(FULL * 0.9, 1.4), alt=ALT)
def near(c):
    kid(c)
    X = line_with_ticks(c, 800, 910, SCALE, 10, every=5, arrows="", labels=False)
    for v in (800, 850, 900):
        c.label((X(v), -0.2), str(v), pos="below", size="footnotesize", color="muted", gap=1.5)
    check("answer", 468 + 357, 825)
    check("tens", 470 + 360, 830)
    check("hundreds", 500 + 400, 900)
    check("near", abs(830 - 825) <= 10, True)
    c.circle((X(825), 0), 0.06, color=None, fill="ink")
    c.label((X(825), -0.2), "825", pos="below", size="large", gap=1.5)
    for v, name in ((830, "830"), (900, "900")):
        c.circle((X(v), 0), 0.06, color=None, fill="accent")
        c.label((X(v), 0.2), name, pos="above", size="large", color="accent", gap=1.5)
    c.path([(X(800) - 0.1, -0.7), (X(910) + 0.1, 0.8)], color=None)
