"""F13, Chapter 6, fig:indp-first-difference. The codes for the bases 10, 11 and 23 and the exponents at which they differ first.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure, tint

_s = importlib.util.spec_from_file_location("f13indp", pathlib.Path(__file__).with_name("f13-indp-opening.py"))
G = importlib.util.module_from_spec(_s)
_s.loader.exec_module(G)
T = G.T

BASES = [10, 11, 23]
CODE = {b: a for b, _, a in G.terms(2, 4, 22)}
CODES = [CODE[b] for b in BASES]
EXPS = [2, 1, 0]
TABLE = [[a.count(T.nat(e)) for e in EXPS] for a in CODES]
assert TABLE == [[2, 1, 1], [2, 1, 0], [2, 0, 0]]


def delta(a, b):
    return max(e for e in EXPS if a.count(T.nat(e)) != b.count(T.nat(e)))


DELTA = [delta(p, q) for p, q in zip(CODES, CODES[1:])]
assert DELTA == [0, 1]

HI = 1.55
ALT = ("A table with three rows for the bases 10, 11 and 23. Each row has the code and its coefficients at the exponents 2, 1 and "
       "0. Base 10 has the coefficients 2, 1, 1, base 11 has 2, 1, 0, and base 23 has 2, 0, 0. In the column of the exponent 0 the first two "
       "rows are framed together. In the column of the exponent 1 the last two rows are framed together. To the right stand the "
       "differences 0 and 1, and next to them the comparison of 0 with 1, which gives the sign less than.")


@figure("f13-indp-first-difference", size=(FULL, HI), alt=ALT)
def first_difference(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    top, dy = H - 0.95, 1.0
    ys = [top - dy * i for i in range(3)]
    col = {e: 5.6 + 1.1 * i for i, e in enumerate(EXPS)}
    for x, words in ((0.6, "base"), (2.9, "code")):
        c.text((x, H - 0.3), words, size="footnotesize", color="muted")
    c.text((4.55, H - 0.3), "exponent", size="footnotesize", color="muted")
    for e in EXPS:
        c.label((col[e], H - 0.3), str(e), pos="center", size="footnotesize", color="muted")
    c.segment((0.2, H - 0.55), (col[0] + 0.5, H - 0.55), color="muted", width=0.5)
    for b, a, row, y in zip(BASES, CODES, TABLE, ys):
        c.label((0.6, y), str(b), pos="center", size="small")
        c.label((2.9, y), T.tex(a), pos="center", size="small")
        for e, k in zip(EXPS, row):
            c.label((col[e], y), str(k), pos="center", size="small")
    for i, e in enumerate(DELTA):
        x, s = col[e], 0.33
        c.rounded_rect(x - s, ys[i + 1] - 0.3, x + s, ys[i] + 0.3, 0.15, color="accent", width=1.1)
        mid = (ys[i] + ys[i + 1]) / 2
        c.arrow((col[0] + 0.45, mid), (col[0] + 1.25, mid), color="accent", width=0.8)
        c.text((col[0] + 1.35, mid), r"$\delta = %d$" % e, pos="right", size="small", color="accent", gap=0)
    c.text((W - 1.25, ys[1] + 0.02), "$0 < 1$, so the", size="footnotesize")
    c.text((W - 1.25, ys[1] - 0.48), "colour is $<$", size="footnotesize")
