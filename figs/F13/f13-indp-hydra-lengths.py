"""F13, Chapter 6, fig:indp-hydra-lengths. The lengths of battles with the head on the right, from the stages 1 to 5.
"""

import math

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)


def steps(a, n):
    k = 0
    while a:
        a, n, k = T.step(a, n), n + 1, k + 1
    return k


LINES = [((T.ONE,), []), ((T.ONE,) * 2, []), ((T.ONE,) * 3, []), ((T.nat(2),), [])]
for a, out in LINES:
    out += [steps(a, n) for n in range(1, 6)]
assert [out for _, out in LINES] == [[3, 4, 5, 6, 7], [9, 12, 15, 18, 21], [21, 28, 35, 42, 49], [13, 36, 91, 218, 505]]

HI = 2.6
ALT = ("Four lines with five points each. The horizontal axis has the first stage from 1 to 5. The vertical axis has the number of "
       "steps on a logarithmic scale with the marks 1, 10, 100 and 1000. The line of omega goes from 3 to 7, the line of omega times 2 "
       "from 9 to 21, and the line of omega times 3 from 21 to 49. The line of omega squared begins at 13, crosses the line of omega times 3 "
       "before stage 2, and ends at 505, far above the others.")


@figure("f13-indp-hydra-lengths", size=(FULL, HI), alt=ALT)
def hydra_lengths(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, y0, dy = 1.9, 2.3, 0.95, 1.65
    for e in range(4):
        y = y0 + dy * e
        c.segment((x0 - 0.5, y), (x0 + 4 * dx + 0.4, y), color="ink" if e == 0 else "light", width=0.6)
        c.label((x0 - 0.6, y), str(10 ** e), pos="left", size="footnotesize", gap=0)
    for i in range(5):
        c.label((x0 + dx * i, y0 - 0.3), str(i + 1), pos="center", size="footnotesize")
    c.text((x0 + 2 * dx, 0.2), "first stage", size="footnotesize", color="muted")
    c.text((x0 - 0.1, y0 + 3 * dy + 0.28), "steps", size="footnotesize", color="muted")
    for a, out in LINES:
        color = "accent" if len(a) == 1 and a[0] != T.ONE else "ink"
        pts = [(x0 + dx * i, y0 + dy * math.log10(k)) for i, k in enumerate(out)]
        c.polyline(pts, color=color, width=1.0)
        for p, k in zip(pts, out):
            c.point(p, r=1.6, color=color)
        up = -0.24 if a == (T.ONE,) else 0.24
        c.label((pts[-1][0], pts[-1][1] + up), str(out[-1]), pos="center", size="footnotesize", color=color)
        c.label((pts[-1][0] + 0.45, pts[-1][1]), T.tex(a), pos="right", size="small", color=color, gap=0)
