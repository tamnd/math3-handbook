"""S20, Chapter 1, fig:npt-term-test (02-npt-formulas.md).

The terms 3n + 2 between 86 and 106 on a number line. The number 100 falls between the terms 98 = a_32 and
101 = a_33, so it is not a term.
"""
from mhb.figlib import FULL, figure

near = [(n, 3 * n + 2) for n in range(28, 35)]
assert near[0][1] == 86 and near[-1][1] == 104
assert all(t != 100 for _, t in near) and (100 - 2) % 3 != 0
assert dict(near)[32] == 98 and dict(near)[33] == 101


@figure("s20-npt-term-test", size=(FULL * 0.9, 0.75), aspect="auto", alt="A number line from 85 to 105. Filled dots mark the terms 86, 89, 92, 95, 98, 101 and 104, three apart, with the names a_28 to a_34 above them. An open dot marks 100, between a_32 = 98 and a_33 = 101.")
def term_test(c):
    c.number_line(85, 105, step=1, every=5, size="scriptsize")
    for n, t in near:
        c.point((t, 0), color="accent", r=2.4)
        c.label((t, 0), f"a_{{{n}}}", pos="above", size="scriptsize", color="accent")
    c.point((100, 0), color="ink", hollow=True, r=2.6)
