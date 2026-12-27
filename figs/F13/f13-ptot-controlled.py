"""F13, Chapter 5, fig:ptot-controlled. The longest controlled sequence from omega * 2 for g(x) = x + 1 and n = 2, found by
taking the largest allowed code in each step.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure, tint

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)


def codes(m):
    """All codes with a norm of exactly m."""
    out = [()] if m == 0 else []
    for r in range(1, m + 1):
        for e in codes(r - 1):
            out += [(e,) + a for a in codes(m - r) if not a or a[0] <= e]
    return out


N, START = 2, (T.ONE, T.ONE)
UPTO = {m: [a for k in range(m + 1) for a in codes(k)] for m in range(8)}
assert len(UPTO[5]) == 37 and all(map(T.is_code, UPTO[7]))
SEQ, a = [], START
while a:
    allowed = N + len(SEQ) + 1
    a = max(b for b in UPTO[min(allowed, 7)] if b < a)   # below omega the number 5 is the largest that occurs
    SEQ.append(a)
assert [T.tex(a) for a in SEQ] == [r"\omega + 1", r"\omega", "5", "4", "3", "2", "1", "0"]
NORM = [T.norm(a) for a in SEQ]
assert NORM == [3, 2, 5, 4, 3, 2, 1, 0]
assert [i for i, m in enumerate(NORM, 1) if m == N + i] == [1, 3]

HI = 2.35
ALT = ("A chart with the steps 1 to 8 on the horizontal axis. Under each step stands a code: omega + 1, omega, 5, 4, 3, 2, 1, "
       "0. The bars have the heights 3, 2, 5, 4, 3, 2, 1 and 0. A line with points rises from the height 3 at step 1 to the "
       "height 10 at step 8. The bar of step 1 and the bar of step 3 reach the line, and all others end below it.")


@figure("f13-ptot-controlled", size=(FULL, HI), alt=ALT)
def controlled(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, y0, dy, w = 1.5, 1.3, 1.05, 0.44, 0.34
    c.segment((x0 + 0.5, y0), (x0 + dx * 8.5, y0), width=0.6)
    for i, (a, m) in enumerate(zip(SEQ, NORM), 1):
        x = x0 + dx * i
        if m:
            c.polygon([(x - w, y0), (x + w, y0), (x + w, y0 + dy * m), (x - w, y0 + dy * m)], fill=tint("accent", 0.65),
                      color="accent", width=0.6)
        c.label((x, y0 + (dy * m - 0.24 if m else 0.24)), str(m), pos="center", size="footnotesize", color="accent")
        c.label((x, y0 - 0.3), T.tex(a), pos="center", size="small")
        c.label((x, y0 - 0.8), str(i), pos="center", size="footnotesize", color="muted")
    line = [(x0 + dx * i, y0 + dy * (N + i)) for i in range(1, 9)]
    c.polyline(line, width=1.0)
    c.points(line, r=1.8)
    c.label((line[5][0] - 0.2, line[5][1] + 0.15), r"\text{budget } n + i", pos="left", size="small", gap=0)
    c.text((x0 + 0.35, y0 - 0.3), "code", pos="left", size="footnotesize", gap=0)
    c.text((x0 + 0.35, y0 - 0.8), "step $i$", pos="left", size="footnotesize", color="muted", gap=0)
    c.text((x0 + 0.35, y0 + dy * 1.5), "norm", pos="left", size="footnotesize", color="accent", gap=0)
