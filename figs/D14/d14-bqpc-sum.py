"""D14, Chapter 8, fig:bqpc-sum. The eight paths of a circuit with three Hadamard gates and a Toffoli gate.

The program walks through all paths and adds their signs at the ends.
"""

from itertools import product

from mhb.figlib import FULL, figure

PATHS = []
for y1, y2, y3 in product((0, 1), repeat=3):
    PATHS.append((["000", f"{y1}00", f"{y1}{y2}0", f"{y1}{y2}{y1 * y2}", f"{y3}{y2}{y1 * y2}"], (-1) ** (y1 * y3)))
SUM = {}
for words, sign in PATHS:
    SUM[words[-1]] = SUM.get(words[-1], 0) + sign
assert SUM == {"000": 2, "100": 0, "010": 1, "110": 1, "011": 1, "111": -1}
EQUAL = sum(1 for u, s in PATHS for v, t in PATHS if u[-1] == v[-1] and u[-1][0] == "1" and s == t)
OTHER = sum(1 for u, s in PATHS for v, t in PATHS if u[-1] == v[-1] and u[-1][0] == "1" and s != t)
assert (EQUAL, OTHER) == (4, 2)

ALT = ("Five columns of words joined by lines from left to right. The first column has the word 000 and the second 000 and 100. The third column has 000, 100, 010 and 110. The "
       "fourth has the same words, but the Toffoli gate has changed 110 to 111. In the fifth column are the ends 000, 100, 010, 110, 011 and 111. Each end 000 and 100 has two lines, from "
       "000 and from 100, and each other end has one line. "
       "The lines of the last step from 100 to 100 and from 111 to 111 are dashed and coloured. "
       "The words above the steps are H on qubit 1, H on qubit 2, Toffoli, and H on qubit 1. At the right stands the sum of the signs for each end: 2, 0, 1, 1, 1 and minus 1. The sum 0 of the end 100 is coloured.")

COLS = [0.0, 2.6, 5.2, 7.4, 10.0]
ROWS = [{"000": 0.0}, {"000": 0.9, "100": -0.9}, {"000": 1.8, "100": 0.6, "010": -0.6, "110": -1.8},
        {"000": 1.8, "100": 0.6, "010": -0.6, "111": -1.8},
        {"000": 2.1, "100": 1.2, "010": 0.1, "110": -0.6, "011": -1.5, "111": -2.2}]


@figure("d14-bqpc-sum", size=(FULL, 2.25), alt=ALT)
def draw(c):
    lines = {(k, w[k], w[k + 1]) for w, _ in PATHS for k in range(4)}
    for k, u, v in sorted(lines):
        minus = k == 3 and u[0] == "1" and v[0] == "1"
        p, q = (COLS[k] + 0.38, ROWS[k][u]), (COLS[k + 1] - 0.38, ROWS[k + 1][v])
        c.segment(p, q, width=1.4 if minus else 0.8, color="accent" if minus else "ink", dash="dashed" if minus else "solid")
    for x, rows in zip(COLS, ROWS):
        for w, y in rows.items():
            c.label((x, y), w, pos="center", size="small")
    for i, words in enumerate((r"H \text{ on qubit } 1", r"H \text{ on qubit } 2", r"\text{Toffoli}", r"H \text{ on qubit } 1")):
        c.label(((COLS[i] + COLS[i + 1]) / 2, 2.75), words, pos="center", size="footnotesize", color="muted")
    c.text((11.6, 2.75), "sum of signs", size="footnotesize", color="muted")
    for w, y in ROWS[4].items():
        c.label((11.6, y), str(SUM[w]), pos="center", size="small", color="accent" if SUM[w] == 0 else "ink")
    c.view(-0.5, 12.8, -2.5, 3.0)
