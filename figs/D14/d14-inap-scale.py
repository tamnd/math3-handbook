"""D14, Chapter 12, fig:inap-scale. The part of the optimum that is reached or excluded, for eight problems."""

import math

from mhb.figlib import FULL, figure, tint

ALPHA = min(2 / math.pi * t / (1 - math.cos(t)) for t in (math.pi * k / 100000 for k in range(1, 100001)))
assert math.isclose(ALPHA, 0.8785672, abs_tol=1e-7)
# name, reached part, its words, start of the excluded part, its words
ROWS = [(r"\text{knapsack}", 1.0, r"1 - \varepsilon", None, ""),
        (r"\text{MAX-3SAT}", 7 / 8, "", 7 / 8, r"7/8"),
        (r"\text{MAX-CUT}", ALPHA, r"0.878", 16 / 17, r"\tfrac{16}{17}"),
        (r"\text{metric tours}", 2 / 3, r"2/3", None, ""),
        (r"\text{vertex cover}", 1 / 2, r"1/2", 6 / 7, r"6/7"),
        (r"\text{set cover}", 0.0, "", 0.0, ""),
        (r"\text{cliques}", 0.0, "", 0.0, ""),
        (r"\text{arbitrary tours}", 0.0, "", 0.0, "")]
assert all(no is None or no >= yes for _, yes, _, no, _ in ROWS)

ALT = ("Eight horizontal bars over a line from 0 to 1. The dark bar of knapsack goes to the right end and has the "
       "label 1 minus epsilon. For MAX-3SAT with exactly three literals the dark bar goes to 7/8, and a hatched bar "
       "fills the rest up to 1. For MAX-CUT the dark bar goes to 0.878 and a hatched bar starts at 16/17, with a small "
       "white space between them. For metric tours a dark bar goes to 2/3, and nothing is hatched. For vertex cover the dark bar "
       "goes to 1/2 and the hatched bar starts at 6/7, with a wide white space between them. For set cover, "
       "cliques and arbitrary tours the whole length is hatched.")

L, H, D = 9.6, 0.34, 0.62


def hatched(c, x0, x1, y):
    step = 0.17
    k = math.floor((x0 - H) / step)
    while k * step < x1:
        a, b = k * step, k * step + H           # from (a, y) to (b, y + H), slope 1
        lo, hi = max(a, x0), min(b, x1)
        if lo < hi:
            c.segment((lo, y + lo - a), (hi, y + hi - a), color="muted", width=0.5)
        k += 1
    c.polygon([(x0, y), (x1, y), (x1, y + H), (x0, y + H)], color="muted", width=0.6)


@figure("d14-inap-scale", size=(FULL, 2.35), alt=ALT)
def scale(c):
    for k, (name, yes, words, no, limit) in enumerate(ROWS):
        y = -k * D
        c.label((-0.15, y + H / 2), name, pos="left", size="small")
        if yes:
            c.polygon([(0, y), (L * yes, y), (L * yes, y + H), (0, y + H)], color=None, fill=tint("accent", 0.35))
            if words:
                c.label((L * yes, y + H / 2), words, pos="left", size="footnotesize", gap=3)
        if no is not None:
            hatched(c, L * no, L, y)
        if limit:
            c.label((L * no, y + H / 2), limit, pos="left", size="footnotesize", gap=3)
    bottom = -(len(ROWS) - 1) * D - 0.18
    c.segment((0, bottom), (L, bottom), width=0.6)
    for x, words in ((0, "0"), (1 / 4, r"\tfrac14"), (1 / 2, r"\tfrac12"), (3 / 4, r"\tfrac34"), (1, "1")):
        c.tick((L * x, bottom), (0, 1))
        c.label((L * x, bottom), words, pos="below", size="footnotesize", gap=3)
