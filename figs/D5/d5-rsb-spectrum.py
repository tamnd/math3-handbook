"""D5, Chapter 7, fig:rsb-spectrum. A message, its codeword in RS_16[15, 5] and the transform of the codeword.

The program computes c_i = f(alpha^i) and C_j = c(alpha^j) in F_16 with alpha^4 = alpha + 1, and checks C_j = f_(-j).
"""

from mhb.figlib import FULL, figure

EXP = [1]
for _ in range(14):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b10011 if a & 16 else a)
LOG = {a: e for e, a in enumerate(EXP)}


def transform(v):
    out = []
    for j in range(15):
        s = 0
        for i, a in enumerate(v):
            if a:
                s ^= EXP[(LOG[a] + i * j) % 15]
        out.append(s)
    return out


F = [EXP[e] for e in (3, 8, 0, 12, 5)] + [0] * 10
C = transform(F)
S = transform(C)
assert S == [F[-j % 15] for j in range(15)]
assert [j for j in range(15) if S[j] == 0] == list(range(1, 11))


def text(v):
    return ", ".join("empty" if a == 0 else str(LOG[a]) for a in v)


ALT = (f"Three rows of 15 cells, numbered 0 to 14. The row f has the exponents {text(F[:5])} and ten empty cells. The "
       f"row c has {text(C)}. The row C has {LOG[S[0]]} in cell 0, empty cells from 1 to 10, and "
       f"{text(S[11:])} in the cells 11 to 14. The cells of the message in the first and the last row are shaded.")


@figure("d5-rsb-spectrum", size=(FULL, 2.3), alt=ALT)
def draw(c):
    for i in range(15):
        c.label((i + 0.5, 0.4), str(i), pos="center", size="scriptsize", gap=0, color="muted")
    for r, (name, v) in enumerate((("f", F), ("c", C), ("C", S))):
        y = -1.75 * r
        c.label((-0.6, y - 0.5), name, pos="center", size="footnotesize", gap=0)
        for i, a in enumerate(v):
            p = [(i, y), (i + 1, y), (i + 1, y - 1), (i, y - 1)]
            if a and r != 1:
                c.region(p, color="accent")
            c.polygon(p, color="muted", width=0.5)
            if a:
                c.label((i + 0.5, y - 0.5), str(LOG[a]), pos="center", size="footnotesize", gap=0)
        if r < 2:
            c.arrow((7.5, y - 1.1), (7.5, y - 1.65), color="ink", width=0.8)
            c.text((7.8, y - 1.375), "transform", pos="right", size="scriptsize", color="muted")
