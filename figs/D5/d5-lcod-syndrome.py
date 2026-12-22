"""D5, Chapter 2, fig:lcod-syndrome. The path of syndrome decoding for the [7,4] Hamming code of A1.

The received word is 0110111 of ex:hamming-run. The program computes the syndrome H y^T with the matrix
eq:hamming-matrix, builds the table of the 8 syndromes and their leaders by weight, looks the syndrome up and
subtracts the leader. It checks the codeword 0110011, and that every leader is 0 or a word of weight 1.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

H = ["1010101", "0110011", "0001111"]
Y = "0110111"


def syndrome(y):
    return "".join(str(sum(int(a) * int(b) for a, b in zip(r, y)) % 2) for r in H)


TABLE = {}
for w in sorted(("".join(t) for t in product("01", repeat=7)), key=lambda w: w.count("1")):
    TABLE.setdefault(syndrome(w), w)
assert len(TABLE) == 8 and max(w.count("1") for w in TABLE.values()) == 1
S = syndrome(Y)
E = TABLE[S]
C = "".join(str(int(a) ^ int(b)) for a, b in zip(Y, E))
assert (S, E, C) == ("101", "0000100", "0110011") and syndrome(C) == "000"

ALT = ("Four boxes from left to right joined by arrows. The first holds the received word y = 0110111, the second the "
       "syndrome 101, the third the leader 0000100 and the fourth the codeword 0110011. Below the second and third "
       "boxes is a table of the 8 syndromes and their leaders, with the row of 101 tinted.")


@figure("d5-lcod-syndrome", size=(FULL, 2.9), alt=ALT)
def path(c):
    xs, w, h = [0, 4.6, 8.4, 13.0], [3.2, 2.2, 3.2, 3.2], 1.1
    for x, wd, word, name in zip(xs, w, [Y, S, E, C], ["received word", "syndrome", "leader", "codeword"]):
        c.rounded_rect(x, 0, x + wd, h, 0.2, color="accent" if name == "codeword" else "ink", width=0.8)
        c.label((x + wd / 2, h / 2), rf"\mathtt{{{word}}}", pos="center", size="footnotesize", gap=0)
        c.text((x + wd / 2, h + 0.1), name, pos="above", size="scriptsize", color="muted")
    for k, words in enumerate([r"H y^{\mathsf T}", "", r"y - e"]):
        p, q = (xs[k] + w[k] + 0.1, h / 2), (xs[k + 1] - 0.1, h / 2)
        c.arrow(p, q, width=0.7)
        if words:
            c.label(((p[0] + q[0]) / 2, h / 2), words, pos="above", size="scriptsize", gap=3)
    c.text(((xs[1] + w[1] + xs[2]) / 2, h / 2), "table", pos="above", size="scriptsize", gap=3)
    for i, (s, e) in enumerate(sorted(TABLE.items(), key=lambda t: int(t[0][::-1], 2))):
        y = -0.75 - 0.62 * i
        if s == S:
            c.region([(4.4, y - 0.31), (11.8, y - 0.31), (11.8, y + 0.31), (4.4, y + 0.31)], color="accent", k=0.75)
        c.label((5.7, y), rf"\mathtt{{{s}}}", pos="center", size="scriptsize", gap=0)
        c.label((10.0, y), rf"\mathtt{{{e}}}", pos="center", size="scriptsize", gap=0)
    c.polygon([(4.4, -0.44), (11.8, -0.44), (11.8, -5.4), (4.4, -5.4)], color="muted", width=0.5)
    c.segment((7.4, -0.44), (7.4, -5.4), color="muted", width=0.5)
