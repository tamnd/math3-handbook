"""F13, Chapter 3, fig:onot-fundamental. The first members of four fundamental sequences. The program computes them and checks
that each sequence goes up and stays below its limit.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

nat, ONE, OMEGA = T.nat, T.ONE, T.OMEGA
LIMITS = [(nat(2),), (nat(2), ONE), (OMEGA,), (OMEGA + ((),),)]
SHOW = 4
ROWS = [[T.step(a, n) for n in range(SHOW)] for a in LIMITS]
assert all(x < y for r in ROWS for x, y in zip(r, r[1:])) and all(r[-1] < a for r, a in zip(ROWS, LIMITS))
TEX = [[T.tex(x) for x in r] for r in ROWS]
assert TEX == [
    [r"\omega", r"\omega \cdot 2", r"\omega \cdot 3", r"\omega \cdot 4"],
    [r"\omega^{2} + 1", r"\omega^{2} + 2", r"\omega^{2} + 3", r"\omega^{2} + 4"],
    [r"\omega", r"\omega^{2}", r"\omega^{3}", r"\omega^{4}"],
    [r"\omega^{\omega}", r"\omega^{\omega} \cdot 2", r"\omega^{\omega} \cdot 3", r"\omega^{\omega} \cdot 4"]]

HI = 2.0
ALT = ("Four lines, one for each limit. On each line are the members with the numbers 0, 1, 2 and 3 as points that come"
       " closer to a hollow point at the right end, the limit. For omega squared they are omega times 1, 2, 3 and 4. "
       "For omega squared + omega they are omega squared + 1, 2, 3 and 4. For omega to the omega they are omega to the "
       "powers 1, 2, 3 and 4. For omega to the power (omega + 1) they are (omega to the omega) times 1, 2, 3 and 4.")


@figure("f13-onot-fundamental", size=(FULL, HI), alt=ALT)
def fundamental(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    xs, end = [1.9, 4.5, 6.8, 8.8], W - 1.0
    c.label((0.55, H - 0.25), "n", pos="center", size="footnotesize", color="muted")
    for n, x in enumerate(xs):
        c.label((x, H - 0.25), str(n), pos="center", size="footnotesize", color="muted")
    c.text((end, H - 0.25), "limit $\\lambda$", size="footnotesize", color="muted")
    for i, (row, lim) in enumerate(zip(TEX, LIMITS)):
        y = H - 1.2 - i * 1.0
        c.label((0.55, y), r"\lambda[n]", pos="center", size="small")
        c.segment((xs[0] - 0.6, y), (end - 0.08, y), color="muted", width=0.5)
        for x, t in zip(xs, row):
            c.point((x, y))
            c.label((x, y + 0.32), t, pos="center", size="small")
        for k in range(1, 7):
            c.point((end - (end - xs[-1]) * 0.66 ** k, y), r=0.8, color="muted")
        c.point((end, y), hollow=True, r=2.2)
        c.label((end, y + 0.32), T.tex(lim), pos="center", size="small", color="accent")
