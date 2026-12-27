"""F13, Chapter 6, fig:indp-hydra-battle. The first eight hydras of the battle from omega^omega at stage 1, by eq:indp-battle-step.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

BATTLE, a, n = [], (T.OMEGA,), 1
while a:
    BATTLE.append((n, a))
    a, n = T.step(a, n), n + 1
assert len(BATTLE) == 37 and [T.tex(a) for _, a in BATTLE[:8]] == [
    r"\omega^{\omega}", r"\omega^{2}", r"\omega \cdot 3", r"\omega \cdot 2 + 4", r"\omega \cdot 2 + 3",
    r"\omega \cdot 2 + 2", r"\omega \cdot 2 + 1", r"\omega \cdot 2"]

HI = 1.75
ALT = ("Eight trees in a row, with the roots at the bottom. The first tree is a path with three edges. In the second tree the root "
       "has one child with two heads. In the third tree the root has three necks with one head each. The next trees have two necks with "
       "one head each and to the right of them 4, 3, 2, 1 and 0 heads on the root. Below the trees stand the stages 1 to 8 "
       "and the ordinals omega to the omega, omega squared, omega times 3, omega times 2 + 4, omega times 2 + 3, omega times 2 + 2, "
       "omega times 2 + 1, omega times 2.")


@figure("f13-indp-hydra-battle", size=(FULL, HI), alt=ALT)
def hydra_battle(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dx, dy = 0.29, 0.75
    wide = [max(dx * T.leaves(a), 1.05 if len(a) < 4 else 1.4) for _, a in BATTLE[:8]]
    gap, x = (W - sum(wide) - 0.1) / 7, 0.05
    for (n, a), w in zip(BATTLE, wide):
        T.draw(c, a, x + w / 2 - T.leaves(a) * dx / 2, 1.5, dx, dy, r=1.4)
        c.text((x + w / 2, 0.85), "stage %d" % n if n == 1 else str(n), size="footnotesize", color="muted")
        c.label((x + w / 2, 0.35), T.tex(a), pos="center", size="footnotesize")
        x += w + gap
