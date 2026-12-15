"""F2, Chapter 4, fig:psc-opening. The two relations of the chapter side by side: a derivation of q and p from p and
q (Gamma derives phi) and the truth table of the same assumption and conclusion (Gamma entails phi), with an arrow
for soundness from left to right and an arrow for completeness from right to left.

The program checks the derivation with the checker of Chapter 3 and checks on the table that each row that makes
the assumption true makes the conclusion true.
"""

import importlib.util
import itertools
import pathlib

from mhb.figlib import FULL, figure

_s = importlib.util.spec_from_file_location("f2pnd", pathlib.Path(__file__).with_name("f2-pnd-opening.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
p, q = "p", "q"

GAMMA = T.conj(p, q)
PHI = T.conj(q, p)
DER = T.rule("andI", PHI, T.rule("andE2", q, T.hyp(GAMMA)), T.rule("andE1", p, T.hyp(GAMMA)))
assert T.check(DER) == [(GAMMA, 0), (GAMMA, 0)]
ROWS = [dict(zip((p, q), r)) for r in itertools.product((1, 0), repeat=2)]
for v in ROWS:
    assert T.value(GAMMA, v) <= T.value(PHI, v)

ALT = ("Two boxes. The left box, headed Gamma derives phi, holds a derivation: from two copies of the assumption p and "
       "q, and elimination gives q and p, and and introduction gives q and p. The right box, headed Gamma entails phi, "
       "holds the truth table of p and q and of q and p, with four rows; the first row, where the assumption is true, "
       "is marked, and the conclusion is true there too. An arrow from the left box to the right box is labelled "
       "soundness, and an arrow back is labelled completeness.")


@figure("f2-psc-opening", size=(FULL, 1.8), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (1.8 - 0.12) * 2.54
    c.view(0, W, 0, H)
    bw = 4.9
    lx, rx = 0.05, W - bw - 0.05
    top, bot = H - 0.05, 0.05
    for x in (lx, rx):
        c.rounded_rect(x, bot, x + bw, top, 0.2, color="muted", width=0.5)
    c.label((lx + bw / 2, top - 0.4), r"\Gamma \vdash \varphi", pos="center", color="accent")
    c.label((rx + bw / 2, top - 0.4), r"\Gamma \models \varphi", pos="center", color="accent")
    c.text((lx + bw / 2, bot + 0.35), "a finite tree of formulas", size="footnotesize", color="muted")
    c.text((rx + bw / 2, bot + 0.35), "a condition on all assignments", size="footnotesize", color="muted")
    m = T.measure(DER)
    T.draw_tree(c, m, lx + (bw - m["w"]) / 2, 1.2)
    # the table
    cols = [p, q, T.tex(GAMMA), T.tex(PHI)]
    xs = [rx + 0.8, rx + 1.4, rx + 2.6, rx + 3.9]
    y0, dy = top - 1.0, 0.45
    for x, h in zip(xs, cols):
        c.label((x, y0), h, pos="center", size="small")
    c.segment((rx + 0.4, y0 - dy / 2), (rx + bw - 0.4, y0 - dy / 2), color="ink", width=0.4)
    c.segment((rx + 1.85, y0 + dy / 2), (rx + 1.85, y0 - 4.5 * dy), color="muted", width=0.4)
    for i, v in enumerate(ROWS):
        y = y0 - (i + 1) * dy
        hit = T.value(GAMMA, v) == 1
        col = "accent" if hit else "ink"
        if hit:
            c.rounded_rect(rx + 0.5, y - dy / 2 + 0.04, rx + bw - 0.5, y + dy / 2 - 0.04, 0.08, color="accent",
                           width=0.4)
        vals = [v[p], v[q], T.value(GAMMA, v), T.value(PHI, v)]
        for x, b in zip(xs, vals):
            c.label((x, y), str(b), pos="center", size="small", color=col)
    ax0, ax1 = lx + bw + 0.15, rx - 0.15
    c.arrow((ax0, H / 2 + 0.45), (ax1, H / 2 + 0.45), color="ink")
    c.text(((ax0 + ax1) / 2, H / 2 + 0.75), "soundness", size="small")
    c.arrow((ax1, H / 2 - 0.45), (ax0, H / 2 - 0.45), color="accent")
    c.text(((ax0 + ax1) / 2, H / 2 - 0.75), "completeness", size="small", color="accent")
