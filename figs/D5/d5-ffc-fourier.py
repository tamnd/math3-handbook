"""D5, Chapter 5, fig:ffc-fourier. The word with 1s at 0, 1 and 4 of length 15 and its transform over F_16.

The entry V_j is the sum of alpha^(ij) over the positions i of the 1s, with alpha^4 = alpha + 1. The program checks the
values of ex:ffc-spectrum, the rule V_2j = V_j^2 and the inverse transform (15 = 1 in F_16).
"""

from mhb.figlib import FULL, figure

EXP = [1]
for _ in range(14):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b10011 if a & 16 else a)
LOG = {a: k for k, a in enumerate(EXP)}
assert len(LOG) == 15 and EXP[4] == 0b0011  # alpha generates, and alpha^4 = alpha + 1


def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[(LOG[a] + LOG[b]) % 15]


ONES = (0, 1, 4)
V = []
for j in range(15):
    s = 0
    for i in ONES:
        s ^= EXP[i * j % 15]
    V.append(s)
assert [LOG.get(a) for a in V] == [0, None, None, 5, None, 0, 10, 10, None, 10, 0, 5, 5, 10, 5]
assert all(V[2 * j % 15] == mul(V[j], V[j]) for j in range(15))
for i in range(15):
    s = 0
    for j in range(15):
        s ^= mul(V[j], EXP[-i * j % 15])
    assert s == (i in ONES)
COSETS = [[1, 2, 4, 8], [3, 6, 9, 12], [5, 10], [7, 11, 13, 14]]
assert all({2 * i % 15 for i in k} == set(k) for k in COSETS)


def name(a):
    return "0" if a == 0 else "1" if a == 1 else rf"\alpha^{{{LOG[a]}}}"


ALT = ("Two rows of 15 cells with the indices 0 to 14. The top row is the word 110010000000000. The bottom row is its "
       "transform: 1, 0, 0, alpha to the 5, 0, 1, alpha to the 10, alpha to the 10, 0, alpha to the 10, 1, alpha to the "
       "5, alpha to the 5, alpha to the 10, alpha to the 5. Below it four horizontal lines with dots join the indices "
       "1, 2, 4, 8, then 3, 6, 9, 12, then 5, 10, then 7, 11, 13, 14.")


@figure("d5-ffc-fourier", size=(FULL, 2.3), alt=ALT)
def spectrum(c):
    top, low, h = 1.75, 0.0, 0.8
    for j in range(15):
        for y, word, on in ((top, "1" if j in ONES else "0", j in ONES), (low, name(V[j]), V[j] != 0)):
            c.polygon([(j, y), (j + 1, y), (j + 1, y + h), (j, y + h)], color="muted", width=0.5,
                      fill="light" if on else "white")
            c.label((j + 0.5, y + h / 2), word, pos="center", size="footnotesize", gap=0)
        c.label((j + 0.5, top + h + 0.25), str(j), pos="center", size="scriptsize", color="muted", gap=0)
    c.label((-0.2, top + h / 2), "v_i", pos="left", size="footnotesize")
    c.label((-0.2, low + h / 2), "V_j", pos="left", size="footnotesize")
    c.arrow((7.5, top - 0.1), (7.5, low + h + 0.1), width=0.8)
    for r, k in enumerate(COSETS):
        y = -0.35 - 0.4 * r
        c.segment((k[0] + 0.5, y), (k[-1] + 0.5, y), color=f"series{r + 1}", width=1.0)
        for i in k:
            c.point((i + 0.5, y), color=f"series{r + 1}", r=2.0)
        c.label((-0.2, y), f"K_{{{k[0]}}}", pos="left", size="scriptsize", color=f"series{r + 1}")
