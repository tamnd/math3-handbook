"""F10, Chapter 12, fig:tmlb-map. The main theorems of Chapters 1 to 11 against Mathlib at commit fc4f59e5.

Each row is a chapter, and each entry is a theorem of the table of Section 12.7, with the shade of its status: in
Mathlib (accent), in part (ink), or not found (muted, in italics). "Not found" means that the search of Section 12.7
found no statement; it does not claim that none exists. The program counts the entries of each status and checks the
counts of the table: 7 in Mathlib, 9 in part, 10 not found.
"""

from mhb.figlib import FULL, figure

M, P, N = "in Mathlib", "in part", "not found"
ROWS = [
    ("1", [("presheaf classifier", M), ("slices", M)]),
    ("2", [("canonical topology", M), ("Zariski site", P)]),
    ("3", [("sheafification", M), ("closed sieves", M), ("comparison", M), ("monos and epis", M)]),
    ("4", [("slices", P), ("Giraud", N)]),
    ("5", [("Grothendieck toposes", P), ("cartesian closed", P)]),
    ("6", [("Kripke-Joyal", N), ("Diaconescu", N)]),
    ("7", [("flat and lex", P), ("flat and filtering", P), ("maps to sheaves", P), ("Deligne", N),
           ("flat functors classify", N)]),
    ("8", [("operators", P), ("associated sheaf", P)]),
    ("9", [("continuum hypothesis", N), ("independence", N)]),
    ("10", [("classifying topos", N), ("Barr", N)]),
    ("11", [("effective topos", N)]),
]
COUNT = {s: sum(1 for _, es in ROWS for _, t in es if t == s) for s in (M, P, N)}
assert COUNT == {M: 7, P: 9, N: 10}
assert [r[0] for r in ROWS] == [str(k) for k in range(1, 12)]
assert all(len(es) <= 4 for ch, es in ROWS if ch != "7") and len(ROWS[6][1]) == 5

ALT = ("Eleven rows, one for each chapter from 1 to 11, with short names of theorems in three shades. In Mathlib: "
       "presheaf classifier and slices in Chapter 1, canonical topology, sheafification, closed sieves, comparison, and "
       "monos and epis. In part: Zariski site, slices of Chapter 4, both entries of Chapter 5, three theorems of "
       "Chapter 7, and both entries of Chapter 8. Not found: Giraud, both entries of Chapter 6, Deligne and the "
       "classifying role of flat functors in Chapter 7, and the rows of Chapters 9 to 11. "
       "A legend at the bottom names the three shades.")

SHADE = {M: "accent", P: "ink", N: "muted"}
XS = [0.45, 2.15, 3.85, 5.55]
DY = 0.27


@figure("f10-tmlb-map", size=(FULL, 3.25), alt=ALT)
def theorem_map(c):
    y = DY
    for ch, entries in ROWS:
        y -= DY
        c.text((0.25, y), ch, pos="left", size="scriptsize", color="muted")
        for i, (name, status) in enumerate(entries):
            if i == 4:
                y -= DY
            words = name if status != N else r"\textit{" + name + "}"
            c.text((XS[i % 4], y), words, pos="right", size="scriptsize", color=SHADE[status])
    y -= DY + 0.12
    for x, s in zip((0.45, 2.15, 3.85), (M, P, N)):
        c.rounded_rect(x, y - 0.07, x + 0.14, y + 0.07, 0.02, color=SHADE[s], width=0.8)
        c.text((x + 0.22, y), s if s != N else r"\textit{" + s + "}", pos="right", size="scriptsize",
               color=SHADE[s])
