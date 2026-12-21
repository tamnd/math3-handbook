"""F7, Chapter 13, fig:tstr-finite. The set model of the simply typed calculus over X = {0, 1}.

Left, the four members of o -> o as arrow diagrams from X to X. Right, the value of the numeral n, the map f to f^n,
at each of the four functions, written as the pair f^n(0) f^n(1). TABLE copies the output of `tstr -k 2 -table 5`
(Example_table in examples/F7/tstr); the program computes the same table from the four functions and checks that it
agrees, and that the rows of 1, 3 and 5 are equal, as are the rows of 2 and 4 (prop:tstr-finite-model).
"""

from mhb.figlib import FULL, figure, tint

FUNS = {"00": (0, 0), "10": (1, 0), "01": (0, 1), "11": (1, 1)}   # f(0) f(1)
NAMES = {"00": "constant 0", "10": "swap", "01": "identity", "11": "constant 1"}
TABLE = """\
     00 10 01 11
  0  01 01 01 01
  1  00 10 01 11
  2  00 01 01 11
  3  00 10 01 11
  4  00 01 01 11
  5  00 10 01 11"""


def power(f, n):
    v = (0, 1)
    for _ in range(n):
        v = (f[v[0]], f[v[1]])
    return f"{v[0]}{v[1]}"


ROWS = [[power(FUNS[k], n) for k in FUNS] for n in range(6)]
assert TABLE.splitlines()[0].split() == list(FUNS)
assert [line.split()[1:] for line in TABLE.splitlines()[1:]] == ROWS
assert ROWS[1] == ROWS[3] == ROWS[5] and ROWS[2] == ROWS[4] and ROWS[1] != ROWS[2]

H = 2.5
ALT = ("Left, four small diagrams of the functions from {0, 1} to {0, 1}: constant 0, swap, identity and constant 1, "
       "each named with its pair f(0) f(1) and drawn as arrows from a left column 0, 1 to a right column 0, 1. "
       "Right, a table with a row for each "
       "numeral from 0 to 5 and a column for each function, giving the pair f^n(0) f^n(1). The rows of 1, 3 and 5 are "
       "shaded alike, and so are the rows of 2 and 4.")


def diagram(c, x, y, key):
    f = FUNS[key]
    for i in (0, 1):
        c.point((x, y + 0.3 * (1 - i)), color="ink", label=str(i), pos="left", size="scriptsize")
        c.point((x + 0.55, y + 0.3 * (1 - i)), color="ink")
    for i in (0, 1):
        c.arrow((x + 0.05, y + 0.3 * (1 - i)), (x + 0.5, y + 0.3 * (1 - f[i])), color="series1", width=0.5)
    c.text((x + 0.275, y - 0.2), f"{NAMES[key]}, {key}", size="scriptsize")


@figure("f7-tstr-finite", size=(FULL, H), alt=ALT)
def finite(c):
    c.view(0, FULL, 0, H)
    for k, key in enumerate(FUNS):
        diagram(c, 0.35 + 1.15 * (k % 2), 1.6 - 1.05 * (k // 2), key)
    xs = [3.35 + 0.45 * j for j in range(4)]
    top = 2.25
    for j, key in enumerate(FUNS):
        c.text((xs[j], top), key, size="scriptsize", color="series1")
    c.text((2.85, top), "$n$", size="scriptsize")
    for n, row in enumerate(ROWS):
        y = top - 0.32 * (n + 1)
        shade = "series1" if n % 2 else "series2" if n else None
        if shade:
            c.region([(3.1, y - 0.13), (5.2, y - 0.13), (5.2, y + 0.13), (3.1, y + 0.13)], color=shade, k=0.88)
        c.text((2.85, y), str(n), size="scriptsize")
        for j, v in enumerate(row):
            c.text((xs[j], y), v, size="scriptsize")
