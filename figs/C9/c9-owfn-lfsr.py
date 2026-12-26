"""C9, Chapter 2, fig:owfn-lfsr. A shift register of length 4 and the linear system that predicts it.

The output satisfies z[k+4] = z[k] + z[k+1] modulo 2 and starts with 0001. The program computes 15 bits, builds the
four equations of the first 8 bits, and asserts by a search over all 16 coefficient words that c = 1100 is the only
solution, that the period is 15, and that each nonzero word of 4 bits occurs one time in a period.
"""

from itertools import product

from mhb.figlib import FULL, figure, style, tint

C = (1, 1, 0, 0)
Z = [0, 0, 0, 1]
while len(Z) < 34:
    Z.append(sum(a * b for a, b in zip(C, Z[-4:])) % 2)
assert Z[:15] == [0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1] and Z[15:30] == Z[:15]
assert len({tuple(Z[k:k + 4]) for k in range(15)}) == 15
GOOD = [c for c in product((0, 1), repeat=4)
        if all(sum(a * b for a, b in zip(c, Z[k:k + 4])) % 2 == Z[k + 4] for k in range(4))]
assert GOOD == [C]

ALT = ("Left: four cells in a row with the bits z k to z k plus 3. Wires from the first two cells meet in a plus sign, "
       "and the sum enters the row at the right end. Right: the first eight output bits 0 0 0 1 0 0 1 1 in four rows of "
       "five, each row moved by one place. The first four bits of a row are the coefficients of one equation, and the "
       "shaded fifth bit is its right side. The solution is c = 1, 1, 0, 0.")


def cell(c, x, y, w, words, shade=False, size="", math=True):
    c.polygon([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], fill=tint("accent", 0.6) if shade else "white",
              color="ink")
    c.label((x + w / 2, y + w / 2), words, pos="center", size=size, math=math)


@figure("c9-owfn-lfsr", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def register(c, d):
    c.view(-2.2, 11.0, -0.6, 9.6)
    for i, name in enumerate(("z_k", "z_{k+1}", "z_{k+2}", "z_{k+3}")):
        cell(c, 2 * i, 5, 2, name, size="footnotesize")
    c.arrow((0, 6), (-1.9, 6))
    c.text((-1.1, 6.1), "out", pos="above", size="footnotesize")
    c.circle((3, 2), 0.55, color="accent")
    c.label((3, 2), "+", pos="center", color="accent")
    c.path([(1, 5), (1, 2), (2.45, 2)], arrow="->")
    c.path([(3, 5), (3, 2.55)], arrow="->")
    c.path([(3.55, 2), (10, 2), (10, 6), (8.05, 6)], arrow="->", color="accent")
    c.label((6.7, 2), "z_{k+4}", pos="below", size="footnotesize", color="accent")
    c.caption = "the register"
    d.view(-2.6, 14.2, -0.6, 9.6)
    for k in range(4):
        y = 6.6 - 2.0 * k
        d.label((-0.4, y + 0.8), f"k={k}", pos="left", size="footnotesize")
        for j in range(5):
            cell(d, 1.6 * j, y, 1.6, str(Z[k + j]), shade=j == 4, size="footnotesize")
        d.label((8.6, y + 0.8), [r"c_3 = 0", r"c_2 = 0", r"c_1 = 1", r"c_0 + c_3 = 1"][k], pos="right",
                size="footnotesize")
    for j in range(4):
        d.label((1.6 * j + 0.8, 8.3), f"c_{j}", pos="above", size="footnotesize")
    d.caption = "four equations from eight bits"
