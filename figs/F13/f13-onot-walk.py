"""F13, Chapter 3, fig:onot-walk. The walk down from omega to the omega with the number 2. The program makes all steps and
checks that the walk meets each code of norm at most 2.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

WALK = [(T.OMEGA,)]
while WALK[-1]:
    WALK.append(T.step(WALK[-1], 2))
assert len(WALK) - 1 == 41 and all(a > b for a, b in zip(WALK, WALK[1:]))
SMALL = [a for a in WALK if T.norm(a) <= 2]
assert SMALL == [T.OMEGA, T.nat(2), T.nat(1), ()]       # all codes of norm at most 2

COLS = 6
ROWS = [WALK[i:i + COLS] for i in range(0, len(WALK), COLS)]
assert [len(r) for r in ROWS] == [COLS] * 7
assert T.tex(WALK[27]) == r"\omega^{2} + 1" and T.tex(WALK[28]) == r"\omega^{2}"

HI = 2.05
ALT = ("Seven rows of six codes, read from left to right and from top to bottom. The number of steps before each row "
       "stands at its left: 0, 6, 12 and so on to 36. The walk begins with omega to the omega, omega cubed and omega "
       "squared times 3, comes to omega squared + 1 after 27 steps and to omega squared after 28 steps, and ends with "
       "omega, 3, 2, 1, 0. The codes omega, 2, 1 and 0 have a thick frame.")


@figure("f13-onot-walk", size=(FULL, HI), alt=ALT)
def walk(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, h = 0.65, 0.64
    w, top = (W - 0.1 - x0) / COLS, H - 0.12
    frames = []
    for i, row in enumerate(ROWS):
        y = top - i * h
        c.label((0.3, y - h / 2 + 0.03), str(i * COLS), pos="center", size="scriptsize", color="muted")
        for j, a in enumerate(row):
            x = x0 + j * w
            box = (x + 0.05, y - h + 0.08, x + w - 0.05, y - 0.02)
            if a in SMALL:
                frames.append(box)
            c.label((x + w / 2, y - h / 2 + 0.03), T.tex(a), pos="center", size="footnotesize")
    for box in frames:
        c.rounded_rect(*box, 0.08, color="accent", width=1.6)
