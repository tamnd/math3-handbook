"""F6, Chapter 13, fig:ctml-map. The chapters of the book in Mathlib.

(a) Each of the twelve chapters before this one, against the file or the folder of Mathlib that holds its main
definitions. A path that ends in a slash is a folder and is drawn in the accent colour. The paths are relative to
Mathlib/CategoryTheory, except Topology/Sheaves/, which is relative to Mathlib. The program checks that the folder
chapters are 5 and 8 to 12, and that the other chapters fit in one or two files.
"""

from mhb.figlib import FULL, figure

ROWS = [
    ("1", "Categories", ["Category/Basic.lean"]),
    ("2", "Functors", ["Functor/Basic.lean", "NatTrans.lean"]),
    ("3", "Equivalences", ["Equivalence.lean"]),
    ("4", "The Yoneda lemma", ["Yoneda.lean"]),
    ("5", "Limits", ["Limits/"]),
    ("6", "Adjunctions", ["Adjunction/Basic.lean"]),
    ("7", "Adjoint functor theorems", ["Adjunction/AdjointFunctorTheorems.lean"]),
    ("8", "Monads", ["Monad/"]),
    ("9", "Abelian categories", ["Preadditive/", "Abelian/"]),
    ("10", "Monoidal categories", ["Monoidal/"]),
    ("11", "Kan extensions", ["Functor/KanExtension/"]),
    ("12", "Sheaves", ["Sites/", "Topology/Sheaves/"]),
]

folders = [n for n, _, paths in ROWS if all(p.endswith("/") for p in paths)]
files = [n for n, _, paths in ROWS if all(p.endswith(".lean") for p in paths)]
assert folders == ["5", "8", "9", "10", "11", "12"]
assert sorted(files + folders, key=int) == [str(k) for k in range(1, 13)]
assert all(len(paths) <= 2 for n, _, paths in ROWS if n in files)

ALT = ("Twelve rows, one for each chapter from 1 to 12. On the left the number and short title of the chapter, an "
       "arrow, and on the right the Mathlib path of its definitions. The rows of Chapters 5 and 8 to 12 end in a "
       "folder and are coloured; the others name one or two Lean files.")

DY = 0.42


@figure("f6-ctml-map", size=(FULL, 2.6), alt=ALT)
def chapter_map(a):
    for k, (n, title, paths) in enumerate(ROWS):
        y = -DY * k
        folder = n in folders
        colour = "accent" if folder else "ink"
        a.text((0.0, y), f"{n}", pos="left", size="scriptsize", color="muted")
        a.text((0.15, y), title, pos="right", size="scriptsize")
        a.arrow((4.1, y), (4.9, y), color="muted")
        a.text((5.0, y), r"\texttt{" + ", ".join(paths) + "}", pos="right", size="scriptsize", color=colour)
