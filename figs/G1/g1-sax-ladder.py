"""G1, Chapter 6, fig:sax-ladder. The implications among the separation and countability axioms.

Each axiom is a box. A solid arrow from P to Q says that each space with P has Q (the definitions of Section 6.2,
thm:sax-second-countable, and compact spaces are Lindelöf). A dashed arrow says that P together with the condition
written on it gives Q (thm:sax-compact-normal and thm:sax-lindelof-normal). The program reads the fifteen spaces of
data/sax-table.csv, the rows of fig:sax-table, and checks each arrow on each row, with the line of ex:sax-k-line added.
It also checks that no solid arrow can be reversed: for each arrow some space has Q and not P.
"""

import csv
from pathlib import Path

from mhb.figlib import FULL, figure

with open(Path(__file__).parent / "data" / "sax-table.csv") as f:
    ROWS = [{k: (v if k == "space" else v == "1") for k, v in r.items()} for r in csv.DictReader(f)]
assert len(ROWS) == 15
# the line of Example 6.2 (the K-line), a Hausdorff space that is not regular; it is not in the table
K_LINE = dict(space="K-line", metric=False, T0=True, T1=True, T2=True, R=False, N=False, C1=True, C2=True, Sep=True,
              Lin=True, Cpt=False)

NODES = {
    "N": ((0.0, 4.0), "normal"),
    "R": ((0.0, 3.0), "regular"),
    "T2": ((0.0, 2.0), "Hausdorff"),
    "T1": ((0.0, 1.0), "T1"),
    "T0": ((0.0, 0.0), "T0"),
    "Cpt": ((5.4, 4.0), "compact"),
    "C2": ((3.3, 3.0), "second countable"),
    "C1": ((2.2, 1.4), "first countable"),
    "Sep": ((3.7, 0.4), "separable"),
    "Lin": ((5.4, 1.4), "Lindelöf"),
}
SOLID = [("N", "R"), ("R", "T2"), ("T2", "T1"), ("T1", "T0"), ("C2", "C1"), ("C2", "Sep"), ("C2", "Lin"),
         ("Cpt", "Lin")]
DASHED = [("Lin", "R", "N", "with regular"), ("Cpt", "T2", "N", "with Hausdorff")]

for p, q in SOLID:
    assert all(r[q] for r in ROWS if r[p]), (p, q)
    assert any(r[p] is False and r[q] for r in ROWS + [K_LINE]), ("reverse", p, q)
for p, extra, q, _ in DASHED:
    assert all(r[q] for r in ROWS + [K_LINE] if r[p] and r[extra]), (p, extra, q)
    assert any(r[p] and not r[q] for r in ROWS), ("needs the condition", p, q)
# for metric spaces the three countability properties below second countable agree with it
for r in ROWS:
    if r["metric"]:
        assert r["C2"] == r["Sep"] == r["Lin"] and r["N"]

ALT = ("A diagram of boxes and arrows. On the left a column: normal, then regular, then Hausdorff, then T1, then T0, "
       "with an arrow down from each box to the next. On the right: second countable at the top, with arrows to first "
       "countable, separable and Lindelöf, and compact at the top right with an arrow to Lindelöf. Two dashed arrows "
       "go to normal: one from compact, marked with Hausdorff, and one from Lindelöf, marked with regular.")

W, H = 0.62, 0.2


def size(key):
    return (W + 0.28, H) if key in ("C2", "C1") else (W, H)


def edge(key, other):
    (x, y), _ = NODES[key]
    (u, v), _ = NODES[other]
    w, h = size(key)
    dx, dy = u - x, v - y
    t = min(w / abs(dx) if dx else 9, h / abs(dy) if dy else 9)
    return (x + t * dx, y + t * dy)


@figure("g1-sax-ladder", size=(FULL * 0.95, 2.6), alt=ALT)
def ladder(c):
    c.view(-0.9, 6.3, -0.35, 4.35)
    for key, ((x, y), name) in NODES.items():
        w, h = size(key)
        sep = key in ("N", "R", "T2", "T1", "T0")
        c.rounded_rect(x - w, y - h, x + w, y + h, r=0.08, color="accent" if sep else "muted", width=0.6)
        if name in ("T1", "T0"):
            c.label((x, y), "T_" + name[1], pos="center", size="footnotesize")
        else:
            c.text((x, y), name, size="footnotesize")
    for p, q in SOLID:
        c.arrow(edge(p, q), edge(q, p), width=0.6)
    for p, _, q, words in DASHED:
        a, b = edge(p, q), edge(q, p)
        c.arrow(a, b, width=0.6, dash="dashed", color="muted")
        t = 0.5 if p == "Cpt" else 0.72
        m = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        c.text(m, words, pos="above" if p == "Cpt" else 65, size="scriptsize", color="muted", gap=3)
