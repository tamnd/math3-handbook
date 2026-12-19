"""A6, Chapter 7, fig:injf-table. Eight Z-modules and five properties.

Rows: Z, Z/n (n >= 2), the free group Z^(N) of finite sequences, Z^N, Z_(p), Q, Q/Z and Z(p^inf). Columns: finitely
generated, free, projective, flat, injective. A filled dot in the accent colour marks a property the module has, an
open circle one it does not have. The program checks the table against the rules of the chapter: over Z, free and
projective agree, flat means torsion-free, injective means divisible, and free implies flat.
"""

from mhb.figlib import FULL, figure

COLS = ["f.g.", "free", "projective", "flat", "injective"]
ROWS = [
    (r"\mathbb{Z}", "YYYYN", False, False),
    (r"\mathbb{Z}/n", "YNNNN", True, False),
    (r"\mathbb{Z}^{(\mathbb{N})}", "NYYYN", False, False),
    (r"\mathbb{Z}^{\mathbb{N}}", "NNNYN", False, False),
    (r"\mathbb{Z}_{(p)}", "NNNYN", False, False),
    (r"\mathbb{Q}", "NNNYY", False, True),
    (r"\mathbb{Q}/\mathbb{Z}", "NNNNY", True, True),
    (r"\mathbb{Z}(p^\infty)", "NNNNY", True, True),
]                                    # (name, marks, has torsion, divisible)

for name, marks, torsion, divisible in ROWS:
    fg, free, proj, flat, inj = (m == "Y" for m in marks)
    assert free == proj                  # over a PID, projective means free
    assert flat == (not torsion)         # flat means torsion-free
    assert inj == divisible              # injective means divisible
    assert not free or flat              # free modules are flat
    assert not (fg and inj)              # a nonzero f.g. group is not divisible

ALT = ("A table with eight rows and five columns. The rows are Z, Z mod n, the direct sum of countably many Z, the "
       "product Z to the N, Z localized at p, Q, Q mod Z and the Prüfer group. The columns are finitely generated, "
       "free, projective, flat and injective. Filled dots mark yes and open circles mark no. Z: yes, yes, yes, "
       "yes, no. Z mod n: yes, then no four times. The direct sum: no, yes, yes, yes, no. Z to the N and Z "
       "localized at p: only flat. Q: flat and injective. Q mod Z and the Prüfer group: only injective.")

DX, DY = 1.15, 0.42


@figure("a6-injf-table", size=(FULL, 2.6), alt=ALT)
def table(c):
    n = len(ROWS)
    for j, name in enumerate(COLS):
        c.label((DX * (j + 1), 0.0), name, pos="center", size="footnotesize", math=False)
    c.segment((-0.6, -0.22), (DX * len(COLS) + 0.5, -0.22), color="muted", width=0.5)
    for i, (name, marks, _, _) in enumerate(ROWS):
        y = -DY * (i + 1) - 0.1
        c.label((0.25, y), name, pos="left", size="footnotesize")
        for j, m in enumerate(marks):
            if m == "Y":
                c.point((DX * (j + 1), y), color="accent", r=2.4)
            else:
                c.point((DX * (j + 1), y), color="ink", hollow=True, r=2.4)
    assert n == 8
