"""D2, Chapter 7, fig:smb-opening. The dictionary of the symbolic method.

Each row names a construction, draws a small example of it, and gives its operation on generating functions. The
objects of B are drawn as coloured boxes with a letter. The method: the program checks the operations on a small
class B with b_1 = 2 (the boxes a and b) by brute force up to size 4: it lists the sequences, the multisets, the sets
and the cycles (sequences up to rotation) of boxes and compares their counts with the coefficients of 1/(1 - 2x),
1/(1 - x)^2, (1 + x)^2 and the cycle formula with Euler's function.
"""

from itertools import product
from math import comb

from mhb.figlib import FULL, figure, style

N = 4
seqs = [sum(1 for _ in product("ab", repeat=n)) for n in range(N + 1)]
msets = [len({tuple(sorted(w)) for w in product("ab", repeat=n)}) for n in range(N + 1)]
psets = [len({frozenset(w) for w in product("ab", repeat=n) if len(set(w)) == n}) for n in range(N + 1)]
cycs = [len({min(w[i:] + w[:i] for i in range(n)) for w in product("ab", repeat=n)}) for n in range(1, N + 1)]
assert seqs == [2 ** n for n in range(N + 1)]
assert msets == [n + 1 for n in range(N + 1)]
assert psets == [comb(2, n) for n in range(N + 1)]
phi = {1: 1, 2: 1, 3: 2, 4: 2}
assert cycs == [sum(phi[d] * 2 ** (n // d) for d in range(1, n + 1) if n % d == 0) // n for n in range(1, N + 1)]

ROWS = [
    (r"\mathcal{E}", "neutral", r"1"),
    (r"\mathcal{Z}", "atom", r"x"),
    (r"\mathcal{A} + \mathcal{B}", "sum", r"A(x) + B(x)"),
    (r"\mathcal{A} \times \mathcal{B}", "product", r"A(x) \, B(x)"),
    (r"\operatorname{SEQ}(\mathcal{B})", "seq", r"\dfrac{1}{1 - B(x)}"),
    (r"\operatorname{MSET}(\mathcal{B})", "mset", r"\prod_{n \ge 1} (1 - x^n)^{-b_n}"),
    (r"\operatorname{PSET}(\mathcal{B})", "pset", r"\prod_{n \ge 1} (1 + x^n)^{b_n}"),
    (r"\operatorname{CYC}(\mathcal{B})", "cyc", r"\sum_{k \ge 1} \dfrac{\varphi(k)}{k} \log \dfrac{1}{1 - B(x^k)}"),
]

ALT = ("A table of eight rows with three columns: the construction, a small picture, and the operation on generating "
       "functions. The neutral class gives 1 and the atom gives x. The sum, a choice of an A box or a B box, gives "
       "A(x) + B(x). The product, an A box beside a B box, gives A(x) B(x). The sequence, a row of B boxes, gives "
       "1/(1 - B(x)). The multiset, boxes with repeats in a bag, gives the product of (1 - x^n) to the power -b_n. "
       "The set, different boxes in a bag, gives the product of (1 + x^n) to the power b_n. The cycle, a row of "
       "boxes with an arrow under it that joins its two ends, gives the sum of phi(k)/k times log 1/(1 - B(x^k)).")

H = 0.86
BOX = 0.42


def box(c, x, y, col, letter):
    c.rounded_rect(x - BOX / 2, y - BOX / 2, x + BOX / 2, y + BOX / 2, 0.07, color=col, width=style.VECTOR,
                   fill=f"{col}!15")
    c.label((x, y), letter, pos="center", size="scriptsize", color=col)


def picture(c, kind, x0, y):
    a, b = "series2", "series1"
    if kind == "neutral":
        c.point((x0 + 0.3, y), color="ink", hollow=True, r=2.2)
    elif kind == "atom":
        c.point((x0 + 0.3, y), color="ink", r=2.2)
    elif kind == "sum":
        box(c, x0 + 0.3, y, a, r"\alpha")
        c.text((x0 + 0.95, y), "or", size="scriptsize", color="muted")
        box(c, x0 + 1.6, y, b, r"\beta")
    elif kind == "product":
        box(c, x0 + 0.3, y, a, r"\alpha")
        box(c, x0 + 0.8, y, b, r"\beta")
    elif kind == "seq":
        for i, s in enumerate(["a", "b", "a", "a"]):
            box(c, x0 + 0.3 + 0.5 * i, y, b, s)
    elif kind in ("mset", "pset"):
        letters = ["a", "a", "b", "b", "b"] if kind == "mset" else ["a", "b", "c"]
        w = 0.5 * len(letters)
        c.rounded_rect(x0 + 0.02, y - 0.33, x0 + 0.08 + w, y + 0.33, 0.25, color="muted", width=style.CTRL)
        for i, s in enumerate(letters):
            box(c, x0 + 0.3 + 0.5 * i, y, b, s)
    elif kind == "cyc":
        cx = x0 + 0.75
        c.arc((cx, y - 0.05), 0.62, 200, 340, color="muted", width=style.CTRL, arrow="->")
        for i, s in enumerate(["a", "b", "b"]):
            box(c, cx + 0.45 * (i - 1), y, b, s)


@figure("d2-smb-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    c.text((0, 0.62), "construction", size="footnotesize", color="muted")
    c.text((3.6, 0.62), "example", size="footnotesize", color="muted")
    c.text((8.6, 0.62), "generating function", size="footnotesize", color="muted")
    c.segment((-1.6, 0.3), (12.2, 0.3), color="ink", width=style.CTRL)
    for i, (name, kind, op) in enumerate(ROWS):
        y = -i * H
        c.label((0, y), name, pos="center", size="footnotesize")
        picture(c, kind, 2.75, y)
        c.label((8.6, y), op, pos="center", size="footnotesize")
