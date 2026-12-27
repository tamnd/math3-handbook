"""F13, Chapter 3, fig:onot-natural-sum. Two codes as sorted columns of terms, and the merged column of their natural sum. The
program merges as step 1 of alg:onot-arithmetic says and compares the result with a sort.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure, tint

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

ONE, OMEGA, nat = T.ONE, T.OMEGA, T.nat
A = (nat(2), ONE, ONE, ONE, ())
B = (OMEGA, ONE, ONE)
FROM, i, j = [], 0, 0       # for each term of the sum, its column (0 or 1) and its place there
while i < len(A) or j < len(B):
    if j == len(B) or i < len(A) and A[i] >= B[j]:
        FROM.append((0, i))
        i += 1
    else:
        FROM.append((1, j))
        j += 1
SUM = tuple((A, B)[s][k] for s, k in FROM)
assert SUM == tuple(sorted(A + B, reverse=True)) and T.is_code(SUM)
assert T.tex(SUM) == r"\omega^{\omega} + \omega^{2} + \omega \cdot 5 + 1"

HI = 2.2
ALT = ("Three columns of terms. Left, in shaded cells: omega squared, omega, omega, omega, 1. Right, in white cells: "
       "omega to the omega, omega, omega. The column in the middle has all eight terms: omega to the omega, omega "
       "squared, five times omega, and 1. A line leads from each term on the left or on the right to its cell in the "
       "middle, which has the same shade.")


@figure("f13-onot-natural-sum", size=(FULL, HI), alt=ALT)
def natural_sum(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    w, h, top = 1.3, 0.5, H - 0.75
    xm, xs = W / 2 - w / 2, (1.6, W - 1.6 - w)
    shade = (tint("accent", 0.75), "white")

    def cell(x, y, code, s):
        c.polygon([(x, y - h), (x + w, y - h), (x + w, y), (x, y)], color="muted", width=0.5, fill=shade[s])
        c.label((x + w / 2, y - h / 2), T.tex((code,)), pos="center", size="small")

    skip = ((len(SUM) - len(A)) / 2 * h, (len(SUM) - len(B)) / 2 * h)
    for s, code in enumerate((A, B)):
        for k, e in enumerate(code):
            cell(xs[s], top - skip[s] - k * h, e, s)
        c.label((xs[s] + w / 2, top - skip[s] + 0.32), r"\alpha" if s == 0 else r"\beta", pos="center", size="small")
    for m, (s, k) in enumerate(FROM):
        cell(xm, top - m * h, (A, B)[s][k], s)
        p = (xs[s] + (w if s == 0 else 0), top - skip[s] - (k + 0.5) * h)
        q = (xm + (0 if s == 0 else w), top - (m + 0.5) * h)
        c.segment(p, q, color="accent" if s == 0 else "muted", width=0.7)
    c.label((W / 2, top + 0.32), r"\alpha \oplus \beta", pos="center", size="small")
