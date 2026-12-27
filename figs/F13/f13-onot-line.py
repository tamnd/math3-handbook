"""F13, Chapter 3, fig:onot-line. The ordinals up to epsilon_0 on a line, with the towers. The program checks that the marked
codes are in increasing order; the distances have no meaning.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

nat, ONE, OMEGA = T.nat, T.ONE, T.OMEGA


def power(e, n=1):
    return (e,) * n


E = [OMEGA]
while len(E) < 4:
    E.append(power(E[-1]))
# the parts of the line: from a tower (or 0) to the next one, with some codes between them and their places in the part
PARTS = [
    ((), E[0], {0.33: nat(1), 0.55: nat(2)}),
    (E[0], E[1], {0.27: power(ONE, 2), 0.5: power(nat(2)), 0.7: power(nat(3))}),
    (E[1], E[2], {0.3: power(OMEGA, 2), 0.59: power(power(nat(2)))}),
]
ROW = [()] + [a for lo, hi, m in PARTS for a in [*m.values(), hi]]
assert all(map(T.is_code, ROW)) and all(a < b for a, b in zip(ROW, ROW[1:])) and ROW[-1] < E[3]
assert T.tex(E[2]) == r"\omega^{\omega^{\omega}}"

HI = 1.0
ALT = ("A line that begins at 0 and ends at a hollow point, epsilon 0. Long marks stand at the towers e0 = omega, e1 ="
       " omega to the omega and e2 = omega to the omega to the omega. Before each tower smaller marks come closer and "
       "closer to it. Some of them have names: 1 and 2, then omega times 2, omega squared and omega cubed, then (omega"
       " to the omega) times 2, and omega to the power (omega squared). After e2 there are dots up to epsilon 0.")


@figure("f13-onot-line", size=(FULL, HI), alt=ALT)
def line(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y, xs = 1.05, [0.3, 2.9, 6.9, 10.6]
    end = W - 0.4
    c.segment((xs[0], y), (xs[-1] + 0.5, y), width=0.8)
    c.segment((xs[-1] + 0.5, y), (end - 0.08, y), width=0.8, dash="dotted")
    c.tick((xs[0], y), (0, 1), length=9)
    c.label((xs[0], y - 0.45), "0", pos="center", size="small")
    for (lo, hi, marks), a, b in zip(PARTS, xs, xs[1:]):
        for t, code in marks.items():
            c.tick((a + t * (b - a), y), (0, 1), length=5)
            c.label((a + t * (b - a), y - 0.45), T.tex(code), pos="center", size="small")
        rest = 1 - max(marks)
        for k in range(1, 9):
            c.tick((b - rest * 0.62 ** k * (b - a), y), (0, 1), length=3, color="muted")
        c.tick((b, y), (0, 1), length=13, color="accent", width=1.4)
        c.label((b, y - 0.45), T.tex(hi), pos="center", size="small", color="accent")
        c.label((b, y + 0.47), f"e_{E.index(hi)}", pos="center", size="small", color="accent")
    c.point((end, y), hollow=True, r=2.2)
    c.label((end, y - 0.45), r"\varepsilon_0", pos="center", size="small")
