"""F5, Chapter 11, fig:tdeg-requirements. The first eight requirements in order of priority.

Each box holds R_i with its condition: chi_A differs from phi^B_e for i = 2e, and chi_B differs from phi^A_e for
i = 2e + 1. An arrow points left to higher priority. The program checks that the conditions alternate as in
def:tdeg-requirement: requirement i reads the set B when i is even and A when i is odd.
"""

from mhb.figlib import FULL, figure, tint

REQS = []
for i in range(8):
    e = i // 2
    own, oracle = ("A", "B") if i % 2 == 0 else ("B", "A")
    REQS.append((i, rf"\chi_{own} \ne \varphi^{oracle}_{e}"))
assert REQS[0][1] == r"\chi_A \ne \varphi^B_0" and REQS[7][1] == r"\chi_B \ne \varphi^A_3"

ALT = ("Eight boxes in a row, R_0 to R_7. R_0 says chi_A differs from phi^B_0, R_1 says chi_B differs from "
       "phi^A_0, and so on up to R_7, chi_B differs from phi^A_3. An arrow below points left, labelled higher "
       "priority.")

BW, GAP = 1.05, 0.12


@figure("f5-tdeg-requirements", size=(FULL, 1.1), alt=ALT)
def requirements(c):
    c.view(-0.1, 8 * (BW + GAP), -0.9, 0.85)
    for i, cond in REQS:
        x0 = i * (BW + GAP)
        c.rounded_rect(x0, -0.3, x0 + BW, 0.6, 0.08, color="ink", width=0.5,
                       fill=tint("accent", 0.88) if i % 2 == 0 else "white")
        c.label((x0 + BW / 2, 0.38), f"R_{i}", pos="center", size="footnotesize")
        c.label((x0 + BW / 2, 0.0), cond, pos="center", size="scriptsize")
    c.arrow((5.0, -0.6), (1.0, -0.6), color="muted", width=0.5)
    c.label((5.1, -0.6), r"\text{higher priority}", pos="right", size="scriptsize", color="muted")
