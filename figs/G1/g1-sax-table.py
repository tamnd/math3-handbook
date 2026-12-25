"""G1, Chapter 6, fig:sax-table. Fifteen spaces of the volume against ten properties, after Steen and Seebach.

The rows are in data/sax-table.csv (1 for has, 0 for lacks), with the reasons in Section 6.5. Before it draws, the
program checks each row against the implications of the chapter: T1 gives T0, Hausdorff gives T1, regular gives
Hausdorff, normal gives regular (Section 6.2); second countable gives first countable, separable and Lindelöf
(thm:sax-second-countable); compact gives Lindelöf; compact Hausdorff and regular Lindelöf give normal
(thm:sax-compact-normal, thm:sax-lindelof-normal); for a metric space normal holds and second countable, separable and
Lindelöf agree (thm:sax-metric-normal, thm:sax-second-countable). It also checks the rows that the chapter proves
directly: the Sorgenfrey line (prop:sax-sorgenfrey), the Sorgenfrey plane (prop:sax-sorgenfrey-plane) and the Moore
plane (prop:sax-moore-plane).
"""

import csv
from pathlib import Path

from mhb.figlib import FULL, figure, tint

COLS = ["T0", "T1", "T2", "R", "N", "C1", "C2", "Sep", "Lin", "Cpt"]
HEAD = [("T_0", True), ("T_1", True), ("T_2", True), ("reg", False), ("nor", False), ("1C", False), ("2C", False),
        ("sep", False), ("Lin", False), ("cpt", False)]
with open(Path(__file__).parent / "data" / "sax-table.csv") as f:
    ROWS = [{k: (v if k == "space" else v == "1") for k, v in r.items()} for r in csv.DictReader(f)]
assert len(ROWS) == 15

IMPLIES = [("T1", "T0"), ("T2", "T1"), ("R", "T2"), ("N", "R"), ("C2", "C1"), ("C2", "Sep"), ("C2", "Lin"),
           ("Cpt", "Lin")]
for r in ROWS:
    for p, q in IMPLIES:
        assert r[q] or not r[p], (r["space"], p, q)
    assert r["N"] or not (r["Cpt"] and r["T2"]), r["space"]
    assert r["N"] or not (r["Lin"] and r["R"]), r["space"]
    if r["metric"]:
        assert r["N"] and r["C1"] and r["C2"] == r["Sep"] == r["Lin"], r["space"]
BY = {r["space"]: r for r in ROWS}
assert [BY["Sorgenfrey line"][k] for k in ("C1", "Sep", "Lin", "C2", "N")] == [True, True, True, False, True]
for name in ("Sorgenfrey plane", "Moore plane"):
    assert [BY[name][k] for k in ("Sep", "R", "N", "Lin")] == [True, True, False, False]

NAMES = {r"\mathbb{R}": (r"\mathbb{R}", True), r"\mathbb{Q}": (r"\mathbb{Q}", True),
         r"cofinite \mathbb{R}": ("cofinite line", False), r"cocountable \mathbb{R}": ("cocountable line", False),
         r"[0,\omega_1)": (r"[0, \omega_1)", True), r"[0,\omega_1]": (r"[0, \omega_1]", True)}

ALT = ("A table with fifteen rows and ten columns. The rows are the spaces R, Q, the Hilbert cube, an uncountable "
       "discrete space, the indiscrete space on two points, the Sierpiński space, the cofinite line, the cocountable "
       "line, the line with two origins, the Sorgenfrey line, the Sorgenfrey plane, the Moore plane, [0, omega_1), "
       "[0, omega_1] and the ordered square. The columns are T0, T1, T2, regular, normal, first countable, second "
       "countable, separable, Lindelöf and compact. Each cell is a filled square when the space has the property and "
       "an empty square when it does not. The Hilbert cube has all ten properties, and R and Q lack only "
       "compactness. The uncountable discrete space lacks second countable, separable, Lindelöf and compact. The "
       "indiscrete space has only the last five properties, and the Sierpiński space has these and T0. The cofinite "
       "line has only T0, T1, separable, Lindelöf and compact. The cocountable line has only T0, T1 and Lindelöf. "
       "The line with two origins lacks T2, regular, normal and compact. The Sorgenfrey line lacks second countable "
       "and compact. The Sorgenfrey plane and the Moore plane lack normal, second countable, Lindelöf and compact. "
       "The space [0, omega_1) lacks second countable, separable, Lindelöf and compact. The space [0, omega_1] lacks "
       "first countable, second countable and separable. The ordered square lacks second countable and separable.")

DX, DY, X0 = 0.62, 0.42, 3.2


@figure("g1-sax-table", size=(FULL, 3.5), aspect="auto", alt=ALT)
def table(c):
    n = len(ROWS)
    c.view(-0.1, X0 + DX * len(COLS) + 0.1, -0.2, DY * (n + 1.3))
    top = DY * n
    for j, (h, m) in enumerate(HEAD):
        x = X0 + DX * (j + 0.5)
        c.label((x, top + 0.25), h, pos="center", size="scriptsize", math=m)
    for i, r in enumerate(ROWS):
        y = top - DY * (i + 0.5)
        if i % 2 == 0:
            c.region([(0, y - DY / 2), (X0 + DX * len(COLS), y - DY / 2), (X0 + DX * len(COLS), y + DY / 2),
                      (0, y + DY / 2)], color="muted", k=0.92)
        name, m = NAMES.get(r["space"], (r["space"], False))
        c.label((0.05, y), name, pos="right", size="scriptsize", math=m, gap=0)
        for j, k in enumerate(COLS):
            x = X0 + DX * (j + 0.5)
            s = 0.11
            box = [(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)]
            if r[k]:
                c.path(box, color="accent", width=0.5, closed=True, fill=tint("accent", 0.25))
            else:
                c.path(box, color="muted", width=0.5, closed=True)
    c.segment((X0, top + 0.5), (X0, 0), color="muted", width=0.4)
    c.segment((X0 + 5 * DX, top + 0.5), (X0 + 5 * DX, 0), color="muted", width=0.4)
