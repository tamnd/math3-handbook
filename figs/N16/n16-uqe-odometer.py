"""N16, Chapter 5, fig:uqe-odometer. The odometer in base 2 on cylinders of length 3 and as an exchange of intervals.

The program asserts that the eight cylinders form one cycle, and that the formula for the intervals agrees with the
odometer on sequences of 12 digits.
"""

from itertools import product

from mhb.figlib import FULL, figure


def tau(x):
    x = list(x)
    for i, d in enumerate(x):
        x[i] = 1 - d
        if d == 0:
            break
    return tuple(x)


def number(x):
    return sum(d / 2 ** (i + 1) for i, d in enumerate(x))


WORDS = sorted(product((0, 1), repeat=3))
w, seen = WORDS[0], []
for _ in range(8):
    seen.append(w)
    w = tau(w)
assert w == WORDS[0] and len(set(seen)) == 8
for x in product((0, 1), repeat=12):
    if 0 in x:
        j = x.index(0)
        assert abs(number(tau(x)) - (number(x) - (1 - 2.0 ** -j) + 2.0 ** (-j - 1))) < 1e-12

ALT = ("Left: a binary tree with the eight words 000 to 111 at its leaves, and curved arrows below the leaves that "
       "join the words in one cycle, from 000 to 100, 010, 110, 001, 101, 011, 111 and back. Right: a graph in the "
       "unit square made of segments of slope 1, over intervals of the lengths one half, one quarter, one eighth and "
       "so on.")


@figure("n16-uqe-odometer", size=(FULL, 2.7), panels=2, share=False, ratios=(1.25, 1), aspect="auto", alt=ALT)
def odometer(left, right):
    level = {0: 3.6, 1: 2.6, 2: 1.6, 3: 0.6}

    def at(v):
        n = 2 ** (3 - len(v))
        i = int("".join(map(str, v)) or "0", 2) * n
        return i + (n - 1) / 2, level[len(v)]

    for k in range(3):
        for v in product((0, 1), repeat=k):
            for d in (0, 1):
                p, q = at(v), at(v + (d,))
                left.segment(p, q, color="muted", width=0.7)
                left.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(d), pos="above left" if d == 0 else "above right",
                           size="scriptsize", gap=1)
    for v in WORDS:
        left.label((at(v)[0], 0.3), "".join(map(str, v)), pos="center", size="footnotesize")
    for v in WORDS:
        x, y = at(v)[0], at(tau(v))[0]
        depth = 0.42 * abs(y - x)
        s = 0.26 if y > x else -0.26  # an arrow starts beside its word and ends below the middle of the next one
        pts = []
        for i in range(31):
            t = i / 30
            pts.append((x + s + (y - x - s) * t, 0.0 - depth * 4 * t * (1 - t)))
        left.polyline(pts, color="accent" if y > x else "ink", width=0.8, arrow="->")

    right.axes(0, 1.09, 0, 1.07, xlabel="x", ylabel=r"\tau(x)", xticks=[0.5, 0.75, 0.875, 1],
               xticklabels=[r"\tfrac12", r"\tfrac34", r"\tfrac78", "1"], yticks=[0.125, 0.25, 0.5, 1],
               yticklabels=[r"\tfrac18", r"\tfrac14", r"\tfrac12", "1"], over=0.0)
    for j in range(7):
        a, b, y = 1 - 2.0 ** -j, 1 - 2.0 ** (-j - 1), 2.0 ** (-j - 1)
        right.segment((b, 0), (b, 1), color="light", width=0.4)
        right.segment((a, y), (b, 2 * y), color="accent", width=1.2)
