"""F13, Chapter 6, fig:indp-cichon. One step of the sequence from 4 and the walk from omega^omega with the number 2.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure, tint

_s = importlib.util.spec_from_file_location("f13indp", pathlib.Path(__file__).with_name("f13-indp-opening.py"))
G = importlib.util.module_from_spec(_s)
_s.loader.exec_module(G)
T = G.T

WALK = [G.code(2, 4)]
while True:
    last = WALK[-1]
    WALK.append(T.step(last, 2))
    if last[-1] == ():
        break
assert [G.value(3, a) for a in WALK] == [27, 27, 27, 27, 27, 26] and WALK[-1] == G.code(3, 26)

HI = 1.62
ALT = ("Two rows of boxes. In the upper row a box at the left end has the number 4 in base 2, and a box at the right end has "
       "the number 26 in base 3. An arrow joins them with the words: put 3 for 2, then subtract 1. In the lower row six boxes have the "
       "codes omega to the omega, omega cubed, omega squared times 3, omega squared times 2 + omega times 3, omega squared times 2 + omega "
       "times 2 + 3, and omega squared times 2 + omega times 2 + 2. Below the first five codes stands 27, below the last one "
       "stands 26. Four arrows are marked limit, and the last one is marked with 1 subtracted.")


@figure("f13-indp-cichon", size=(FULL, HI), alt=ALT)
def cichon(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    wide = [0.75, 0.75, 1.0, 1.85, 2.45, 2.45]
    gap = (W - sum(wide) - 0.1) / 5
    lo, hi, x, box = 0.8, 1.45, 0.05, []
    for a, w in zip(WALK, wide):
        limit = a[-1] != ()
        c.polygon([(x, lo), (x + w, lo), (x + w, hi), (x, hi)], fill=tint("accent", 0.75) if limit else "white", color="muted",
                  width=0.6)
        c.label((x + w / 2, (lo + hi) / 2), T.tex(a), pos="center", size="footnotesize")
        c.label((x + w / 2, lo - 0.27), str(G.value(3, a)), pos="center", size="small", color="accent")
        box.append((x, x + w))
        x += w + gap
    for i, (p, q) in enumerate(zip(box, box[1:])):
        c.arrow((p[1] + 0.03, 1.12), (q[0] - 0.03, 1.12), color="accent" if i < 4 else "ink", width=0.8)
        c.text(((p[1] + q[0]) / 2, hi + 0.2), "limit" if i < 4 else "$-1$", size="footnotesize", color="accent" if i < 4 else "ink")
    lo, hi = 2.75, 3.4
    ends = [(0.05, 2.2, "4 in base 2"), (W - 2.45, W - 0.05, "26 in base 3")]
    for x, y, words in ends:
        c.polygon([(x, lo), (y, lo), (y, hi), (x, hi)], fill="white", color="ink", width=0.7)
        c.text(((x + y) / 2, (lo + hi) / 2), words, size="small")
    c.arrow((ends[0][1] + 0.05, 3.07), (ends[1][0] - 0.05, 3.07), width=0.9)
    c.text(((ends[0][1] + ends[1][0]) / 2, 3.35), "put 3 for 2, then subtract 1", size="footnotesize")
    c.text((0.05, 0.17), "with 3 for $\\omega$", pos="right", size="footnotesize", color="accent", gap=0)
