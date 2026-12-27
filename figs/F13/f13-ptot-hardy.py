"""F13, Chapter 5, fig:ptot-hardy. The walk for H_{omega^2}(1), computed by the steps of eq:ptot-hardy-step.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure, tint

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

WALK = [((T.nat(2),), 1)]
while WALK[-1][0]:
    a, n = WALK[-1]
    WALK.append((T.step(a, n), n + (a[-1] == ())))
assert [T.tex(a) for a, _ in WALK] == [r"\omega^{2}", r"\omega \cdot 2", r"\omega + 2", r"\omega + 1", r"\omega", "4", "3",
                                      "2", "1", "0"]
assert [n for _, n in WALK] == [1, 1, 1, 2, 3, 3, 4, 5, 6, 7]

HI = 1.35
ALT = ("Ten boxes in a row, joined by arrows. Each box has a code above and a number below. The codes are omega squared, omega "
       "times 2, omega + 2, omega + 1, omega, 4, 3, 2, 1, 0. The numbers are 1, 1, 1, 2, 3, 3, 4, 5, 6, 7. The boxes with a "
       "limit code, the first, the second and the fifth, are shaded, and the arrows after them have the word limit.")


@figure("f13-ptot-hardy", size=(FULL, HI), alt=ALT)
def hardy(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    w, lo, mid, hi = 1.0, 0.35, 1.1, 1.95
    d = (W - w - 0.1) / (len(WALK) - 1)
    for i, (a, n) in enumerate(WALK):
        x = 0.05 + d * i
        limit = bool(a) and a[-1] != ()
        c.polygon([(x, mid), (x + w, mid), (x + w, hi), (x, hi)], fill=tint("accent", 0.75) if limit else "white",
                  color="muted", width=0.6)
        c.polygon([(x, lo), (x + w, lo), (x + w, mid), (x, mid)], fill="white", color="muted", width=0.6)
        c.label((x + w / 2, (mid + hi) / 2), T.tex(a), pos="center", size="small")
        c.label((x + w / 2, (lo + mid) / 2), str(n), pos="center", size="small", color="accent")
        if a:
            c.arrow((x + w + 0.03, mid), (x + d - 0.03, mid), color="accent" if limit else "ink", width=0.8)
            if limit:
                c.text((x + (w + d) / 2, hi + 0.27), "limit", size="footnotesize", color="accent")
