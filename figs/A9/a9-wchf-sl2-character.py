"""A9, Chapter 12, fig:wchf-sl2-character. The character of V(4), and its product with x - x^(-1).

The program multiplies the Laurent polynomials and checks that four pairs of terms cancel and that x^5 - x^(-5) remains.
"""

from collections import Counter

from mhb.figlib import FULL, figure

U = 0.36
CH = {k: 1 for k in (4, 2, 0, -2, -4)}
UP = {k + 1: 1 for k in CH}
DOWN = {k - 1: -1 for k in CH}
TOTAL = Counter(UP)
for k, v in DOWN.items():
    TOTAL[k] += v
REST = {k: v for k, v in TOTAL.items() if v}
PAIRS = sorted(set(UP) & set(DOWN))
assert REST == {5: 1, -5: -1} and PAIRS == [-3, -1, 1, 3]
ALT = ("On the left a vertical axis with dots at the weights 4, 2, 0, -2 and -4. On the right three columns. The first has "
       "plus signs at 5, 3, 1, -1, -3. The second has minus signs at 3, 1, -1, -3, -5. Dotted lines join the four pairs at "
       "3, 1, -1 and -3. The third column has a plus sign at 5 and a minus sign at -5.")


@figure("a9-wchf-sl2-character", size=(FULL, 3.6), alt=ALT)
def character(c):
    c.segment((0, -5.4 * U), (0, 5.4 * U), color="muted", width=0.6)
    for k in range(-5, 6):
        c.segment((-0.06, k * U), (0.06, k * U), color="muted", width=0.5)
        if k in CH:
            c.circle((0, k * U), 0.11, fill="accent", color="accent", width=0.5)
            c.label((0, k * U), str(k), pos="left", size="footnotesize", gap=10)
    c.label((0, 6.3 * U), r"\operatorname{ch} V(4)", pos="center", size="small")
    X = (2.3, 3.8, 5.6)
    for x, name in zip(X, (r"x \operatorname{ch} V(4)", r"-x^{-1}\operatorname{ch} V(4)", r"x^5 - x^{-5}")):
        c.label((x, 6.3 * U), name, pos="center", size="small")
    for k in range(-5, 6, 2):
        c.label((1.75, k * U), str(k), pos="left", size="footnotesize", gap=2, color="muted")
    for k in PAIRS:
        c.segment((X[0] + 0.14, k * U), (X[1] - 0.14, k * U), color="muted", width=0.8, dash="dotted")
    for x, terms in zip(X, (UP, DOWN, REST)):
        for k, v in terms.items():
            gone = k in PAIRS
            col = "accent" if v > 0 else "ink"
            c.circle((x, k * U), 0.13, fill="white", color="muted" if gone else col, width=0.7 if gone else 1.4)
            c.label((x, k * U), "+" if v > 0 else "-", pos="center", size="footnotesize", color=col)
    c.arrow((X[1] + 0.55, 0), (X[2] - 0.45, 0), color="muted", width=0.8)
