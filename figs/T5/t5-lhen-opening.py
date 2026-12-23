"""T5, Chapter 3, fig:lhen-opening. The residue classes modulo 2^m that contain a root of x^3 + x^2 - 2x + 8 in Z_2.

The roots are found modulo 2^40 by Newton's method. The program checks the residues modulo 256, the split of the even
roots modulo 4, and that the class of each node contains solutions modulo each higher power.
"""

from mhb.figlib import FULL, figure, tint

Q = 2 ** 40


def P(x):
    return x ** 3 + x ** 2 - 2 * x + 8


def root(a):
    for _ in range(8):
        d = 3 * a * a + 2 * a - 2
        n = P(a)
        while d % 2 == 0:
            assert n % 2 == 0
            d, n = d // 2, n // 2
        a = (a - n * pow(d, -1, Q)) % Q
    assert P(a) % 2 ** 38 == 0
    return a


ROOTS = [root(1), root(0), root(2)]
assert [r % 256 for r in ROOTS] == [169, 44, 42]
LEVELS = range(1, 9)
ROWS = [[r % 2 ** m for m in LEVELS] for r in ROOTS]
assert ROWS[1][0] == ROWS[2][0] and all(a != b for a, b in zip(ROWS[1][1:], ROWS[2][1:]))
assert all(ROWS[0][i] not in (ROWS[1][i], ROWS[2][i]) for i in range(8))

ALT = ("Three rows of classes, with one column for each modulus from 2 to 256. The odd root runs through "
       f"{', '.join(map(str, ROWS[0]))}. The even roots start in the common class 0 modulo 2. From modulus 4 on they are "
       f"in the classes {', '.join(map(str, ROWS[1][1:]))} and {', '.join(map(str, ROWS[2][1:]))}.")


@figure("t5-lhen-opening", size=(FULL, 2.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(0.0, 9.3, -0.75, 3.75)
    y = [2.4, 1.2, 0.0]
    w, h = 0.3, 0.36

    def at(k, i):
        return 0.6 if k and not i else y[k]

    for k in range(3):
        for i in range(7):
            c.segment((i + 1 + w, at(k, i)), (i + 2 - w, at(k, i + 1)), color="muted", width=0.8)
        c.segment((8 + w, y[k]), (9.2, y[k]), color="muted", width=0.8, dash="dotted")
    for k in range(3):
        for i, r in enumerate(ROWS[k]):
            if k == 2 and i == 0:
                continue
            c.rounded_rect(i + 1 - w, at(k, i) - h, i + 1 + w, at(k, i) + h, 0.12, color="accent", width=0.8,
                           fill=tint("accent", 0.75))
            c.label((i + 1, at(k, i)), str(r), pos="center", size="footnotesize")
    for i, m in enumerate(LEVELS):
        c.label((i + 1, 3.35), str(2 ** m), pos="center", size="footnotesize", color="muted")
    c.text((0.55, 3.35), "mod", pos="left", size="footnotesize", color="muted")
