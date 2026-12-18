"""F5, Chapter 4, fig:murec-coding. The code of a configuration, built from the right.

The first configuration of the program Add of Chapter 1 on the input 1, 0 is (1; 0, 1, 0, 0): instruction 1 next, and
the registers R0 to R3, since Add names R3. Its code is code(1, 0, 1, 0, 0) by eq:murec-config-code, where
code(a1, ..., an) = 1 + pi(a1, code(a2, ..., an)) and pi(m, n) = T(m + n) + n. The program builds the code from the
right and checks the partial codes 1, 3, 14, 120 and 7502 that the caption states.
"""

from f5kit import ADD, pair, seq_code, start

from mhb.figlib import FULL, figure

CONF = start(ADD, 1, 0)
assert CONF == (1, (0, 1, 0, 0))
ENTRIES = [CONF[0], *CONF[1]]
PARTIAL = [seq_code(*ENTRIES[i:]) for i in range(len(ENTRIES) - 1, -1, -1)]
assert PARTIAL == [1, 3, 14, 120, 7502]
for i, p in enumerate(PARTIAL):
    prev = PARTIAL[i - 1] if i else 0
    assert p == 1 + pair(ENTRIES[len(ENTRIES) - 1 - i], prev)

ALT = ("The configuration (1; 0, 1, 0, 0) written as the five entries l = 1, R0 = 0, R1 = 1, R2 = 0, R3 = 0. Below, "
       "a chain of codes from the right: code(0) = 1 + pi(0, 0) = 1, code(0, 0) = 1 + pi(0, 1) = 3, code(1, 0, 0) = "
       "1 + pi(1, 3) = 14, code(0, 1, 0, 0) = 1 + pi(0, 14) = 120, and code(1, 0, 1, 0, 0) = 1 + pi(1, 120) = 7502.")


@figure("f5-murec-coding", size=(FULL, 2.1), alt=ALT)
def coding(c):
    c.view(-0.2, 6.4, -1.95, 0.55)
    names = [r"\ell", "R_0", "R_1", "R_2", "R_3"]
    cw = 0.6
    for j, (n, v) in enumerate(zip(names, ENTRIES)):
        x = 1.6 + j * cw
        c.path([(x, 0), (x + cw, 0), (x + cw, 0.32), (x, 0.32)], closed=True, color="muted", width=0.5)
        c.label((x + cw / 2, 0.16), str(v), pos="center", size="small")
        c.label((x + cw / 2, 0.32), n, pos="above", size="scriptsize", color="muted")
    c.text((1.5, 0.16), "the configuration", pos="left", size="footnotesize", color="accent")
    rows = []
    for i, p in enumerate(PARTIAL):
        tail = ENTRIES[len(ENTRIES) - 1 - i:]
        prev = PARTIAL[i - 1] if i else 0
        head = ENTRIES[len(ENTRIES) - 1 - i]
        rows.append(rf"\operatorname{{code}}({', '.join(map(str, tail))}) = 1 + \pi({head}, {prev}) = {p}")
    for i, r in enumerate(rows):
        c.label((0.3, -0.3 - 0.3 * i), r, pos="right", size="footnotesize",
                color="accent" if i == len(rows) - 1 else "ink")
    c.text((3.7, -0.9), "built from the right:", pos="right", size="scriptsize", color="muted")
    c.text((3.7, -1.1), "one entry more", pos="right", size="scriptsize", color="muted")
    c.text((3.7, -1.3), "in each row", pos="right", size="scriptsize", color="muted")
