"""F13, Chapter 4, fig:gent-elimination. The heights in the elimination of cuts, from omega + 5. The program computes the
powers of 2 as codes.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)


def power2(a):
    """2^a as a code: for a = w*b + n it is w^b * 2^n."""
    n = a.count(())
    # an exponent e = 1 + f of a gives the exponent f of b; for an infinite e this is e itself
    b = tuple(e[:-1] if set(e) == {()} else e for e in a if e)
    return (b,) * 2 ** n


A = [T.OMEGA + T.nat(5)]
while len(A) < 5:
    A.append(power2(A[-1]))
NAMES = [T.tex(a) for a in A]
assert NAMES[:4] == [r"\omega + 5", r"\omega \cdot 32", r"\omega^{32}", r"\omega^{\omega^{31}}"]
assert all(map(T.is_code, A)) and A == sorted(A)

HI = 1.2
ALT = ("A line from 0 to a hollow point for epsilon 0. Marks stand at omega, omega + 5, omega times 32, omega to the 32 and "
       "omega to the omega to the 31, and then the line is dotted. An arrow in the form of a bow leads from each mark to the "
       "next one, from omega + 5 on. Each bow carries the words 2 to the alpha.")


@figure("f13-gent-elimination", size=(FULL, HI), alt=ALT)
def elimination(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y, xs, end = 0.95, [2.7, 5.3, 7.9, 10.6], W - 0.4
    c.segment((0.4, y), (11.5, y), width=0.8)
    c.segment((11.5, y), (end - 0.08, y), width=0.8, dash="dotted")
    for x, s in ((0.4, "0"), (1.5, r"\omega")):
        c.tick((x, y), (0, 1), length=7)
        c.label((x, y - 0.5), s, pos="center", size="small")
    for x, s in zip(xs, NAMES):
        c.tick((x, y), (0, 1), length=11, color="accent", width=1.3)
        c.label((x, y - 0.5), s, pos="center", size="small")
    for a, b in zip(xs, xs[1:]):
        m, r = (a + b) / 2, (b - a) / 2 - 0.1
        pts = [(m - r + 2 * r * k / 40, y + 0.28 + 3.4 * (k / 40) * (1 - k / 40)) for k in range(41)]
        c.path(pts[:-1], color="accent", width=0.9)
        c.arrow(pts[-3], pts[-1], color="accent", width=0.9)
        c.label((m, y + 1.4), r"2^\alpha", pos="center", size="footnotesize", color="accent")
    c.point((end, y), hollow=True, r=2.2)
    c.label((end, y - 0.5), r"\varepsilon_0", pos="center", size="small")
