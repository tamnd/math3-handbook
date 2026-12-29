"""A14, Chapter 3, fig:stn-back-and-forth. The maps h_0, h_1 and h_2 of the example ex:stn-back-and-forth. In each
row the upper line shows the atoms of A_k as intervals of the Cantor set, the lower line shows their images as
cylinders of 2^N (a cylinder [t] drawn as the binary interval of the word t), and a line joins each atom to its image.
Checked: the atoms of each row partition the row above; the images follow the text (C[0, 1/9] to [01], C[2/9, 1/3]
to [00], C[2/3, 7/9] to [11], C[8/9, 1] to [10]); h_2 extends h_1, since the images of the two halves of an atom
make up the image of the atom; and b_0 = [01] cup [11] is the image of C[0, 1/9] cup C[2/3, 7/9]."""

from fractions import Fraction as Fr

from mhb.figlib import figure

ROWS = [
    {(Fr(0), Fr(1)): ""},
    {(Fr(0), Fr(1, 3)): "0", (Fr(2, 3), Fr(1)): "1"},
    {(Fr(0), Fr(1, 9)): "01", (Fr(2, 9), Fr(1, 3)): "00", (Fr(2, 3), Fr(7, 9)): "11", (Fr(8, 9), Fr(1)): "10"},
]


def binary(t):
    a = sum(Fr(int(d), 2 ** (i + 1)) for i, d in enumerate(t))
    return a, a + Fr(1, 2 ** len(t))


for k in (1, 2):
    for (a, b), t in ROWS[k].items():
        parent = [(u, v) for (u, v) in ROWS[k - 1] if u <= a and b <= v]
        assert len(parent) == 1 and t[:-1] == ROWS[k - 1][parent[0]]
assert sorted(binary(t) for t in ROWS[2].values()) == [binary(t) for t in ("00", "01", "10", "11")]
assert {t for iv, t in ROWS[2].items() if iv in ((0, Fr(1, 9)), (Fr(2, 3), Fr(7, 9)))} == {"01", "11"}

W = 4.0
NAME = {Fr(0): "0", Fr(1, 9): r"\frac{1}{9}", Fr(2, 9): r"\frac{2}{9}", Fr(1, 3): r"\frac{1}{3}",
        Fr(2, 3): r"\frac{2}{3}", Fr(7, 9): r"\frac{7}{9}", Fr(8, 9): r"\frac{8}{9}", Fr(1): "1"}

ALT = ("Three rows, for h_0, h_1 and h_2. In each row an upper line shows intervals of the Cantor set and a lower "
       "line shows cylinders, and thin lines join each interval to its image. Row h_0: C goes to the whole space. "
       "Row h_1: C[0, 1/3] goes to [0] and C[2/3, 1] goes to [1]. Row h_2: C[0, 1/9] goes to [01], C[2/9, 1/3] to "
       "[00], C[2/3, 7/9] to [11] and C[8/9, 1] to [10], so two of the lines cross.")


@figure("a14-stn-back-and-forth", size=(4.6, 3.2), alt=ALT)
def back_and_forth(c):
    for k, row in enumerate(ROWS):
        y = -1.45 * k
        c.label((-0.35, y - 0.35), f"h_{k}", pos="left", size="scriptsize")
        for (a, b), t in row.items():
            u, v = binary(t)
            c.segment((W * a, y), (W * b, y), color="ink", width=1.6)
            c.segment((W * u + 0.04, y - 0.7), (W * v - 0.04, y - 0.7), color="accent", width=1.6)
            c.segment((W * (a + b) / 2, y - 0.05), (W * (u + v) / 2, y - 0.65), color="muted", width=0.4)
            c.label((W * (u + v) / 2, y - 0.7), f"[{t}]" if t else r"2^{\mathbb{N}}", pos="below",
                    size="scriptsize", color="accent")
        ends = sorted({e for iv in row for e in iv})
        for e in ends:
            c.label((W * e, y), NAME[e], pos="above", size="scriptsize")
