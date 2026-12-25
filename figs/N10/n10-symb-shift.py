"""N10, Chapter 8, fig:symb-shift. The shift map, on a sequence and on the Cantor set.

(a) The sequence s = 1011 0010 ... and its image sigma(s): each symbol moves one place to the left and the first is
lost. (b) Through the homeomorphism h(s) = sum 2 s_k 3^-(k+1) of thm:tych-cantor-cube, the shift becomes the map
g of the Cantor set C, with g(x) = 3x on [0, 1/3] and g(x) = 3x - 2 on [2/3, 1]. Its graph is drawn over the 16 intervals of the fourth stage of C: on the left
eight it is y = 3x and on the right eight y = 3x - 2. Each piece covers an interval of the third stage, so g is two
to one. The program checks h(sigma(s)) = g(h(s)) for 200 random sequences of 40 symbols.
"""

import random

from n10symb import all_words, cantor_interval

from mhb.figlib import FULL, figure, style

SEQ = (1, 0, 1, 1, 0, 0, 1, 0)


def h(s):
    return sum(2 * x * 3.0 ** -(k + 1) for k, x in enumerate(s))


def g(x):
    return 3 * x if x <= 1 / 3 else 3 * x - 2


rng = random.Random(1)
for _ in range(200):
    s = tuple(rng.randint(0, 1) for _ in range(40))
    assert abs(h(s[1:]) - g(h(s))) < 1e-12
IV4 = [cantor_interval(w) for w in all_words(4)]
IV3 = sorted(cantor_interval(w) for w in all_words(3))
images = sorted((g(a), g(b)) for a, b in IV4)
for k, (a, b) in enumerate(IV3):
    assert sum(1 for x, y in images if abs(x - a) < 1e-12 and abs(y - b) < 1e-12) == 2

ALT = ("Two panels. Left: two rows of eight boxes with the binary symbols 1 0 1 1 0 0 1 0 and 0 1 1 0 0 1 0 and "
       "three dots, with slanted arrows from each box of the top row, except the first, to the box below and to its "
       "left. Right: a square with the Cantor set marked on both axes, and sixteen short steep segments over the "
       "Cantor intervals of the horizontal axis, on two lines of slope 3.")


@figure("n10-symb-shift", size=(FULL, 2.1), panels=2, share=False, ratios=(1.15, 1), aspect="auto", alt=ALT)
def shift(a, b):
    a.view(-1.3, 8.4, -2.9, 1.0)
    rows = ((0, SEQ, "s"), (-2, SEQ[1:] + (None,), "\\sigma(s)"))
    for y, seq, name in rows:
        a.label((-0.15, y + 0.4), name, pos="left", size="footnotesize")
        for i, x in enumerate(seq):
            a.path([(i, y), (i + 0.8, y), (i + 0.8, y + 0.8), (i, y + 0.8)], color="ink", width=style.AXIS,
                   closed=True)
            a.text((i + 0.4, y + 0.4), "\\dots" if x is None else str(x), size="footnotesize", math=x is None)
    for i in range(1, 8):
        a.arrow((i + 0.3, -0.05), (i - 0.6, -1.15), color="accent", width=style.CTRL)
    a.text((0.4, 0.95), "$s_0$", size="scriptsize")
    b.view(-0.12, 1.12, -0.12, 1.12)
    b.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[1 / 3, 2 / 3, 1], yticks=[1 / 3, 2 / 3, 1],
           xticklabels=["\\tfrac13", "\\tfrac23", "1"], yticklabels=["\\tfrac13", "\\tfrac23", "1"], over=0.06)
    for lo, hi in IV4:
        b.path([(lo, 0), (hi, 0)], color="accent", width=2.4)
        b.path([(0, lo), (0, hi)], color="accent", width=2.4)
        b.path([(lo, g(lo)), (hi, g(hi))], color="ink", width=style.CURVE)
    b.path([(0, 1), (1, 1), (1, 0)], color="muted", width=style.CTRL, dash="dashed")
