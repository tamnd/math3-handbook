"""F6, Chapter 13, fig:ctml-folders. The largest folders of Mathlib/CategoryTheory.

(a) The 14 largest folders of Mathlib/CategoryTheory at the pin of the book, by their number of Lean files,
subfolders included, as counted by the script of the section. The coloured bars mark the folders of the definitions
of Chapters 1, 2, 5, 6, 7, 9, 10, 11 and 12. The program checks that the 14 folders hold 827 of the 1140 files.
"""

from mhb.figlib import FULL, figure

COUNTS = [("Limits", 214), ("Sites", 119), ("Monoidal", 100), ("Abelian", 61), ("Functor", 47),
          ("Bicategory", 45), ("Localization", 44), ("ObjectProperty", 37), ("Preadditive", 34),
          ("Triangulated", 31), ("Presentable", 25), ("MorphismProperty", 25), ("Category", 23), ("Adjunction", 22)]
CHAPTERS = {"Category": [1], "Functor": [2, 11], "Limits": [5], "Adjunction": [6, 7], "Preadditive": [9],
            "Abelian": [9], "Monoidal": [10], "Sites": [12]}
TOTAL, TOP = 1140, 57
assert len(COUNTS) == 14 and sum(n for _, n in COUNTS) == 827
assert [n for _, n in COUNTS] == sorted((n for _, n in COUNTS), reverse=True)
assert sorted(c for cs in CHAPTERS.values() for c in cs) == [1, 2, 5, 6, 7, 9, 9, 10, 11, 12]
assert set(CHAPTERS) <= {name for name, _ in COUNTS}

ALT = ("A horizontal bar chart of fourteen folders, from Limits with 214 files down to Adjunction with 22. The bars "
       "of Limits, Sites, Monoidal, Abelian, Functor, Preadditive, Category and Adjunction are coloured; the "
       "others are grey.")

DY, UNIT = 0.32, 0.03


@figure("f6-ctml-folders", size=(FULL, 2.4), alt=ALT)
def folders(a):
    for k, (name, n) in enumerate(COUNTS):
        y = -DY * k
        colour = "accent" if name in CHAPTERS else "light"
        a.polygon([(0, y - 0.11), (UNIT * n, y - 0.11), (UNIT * n, y + 0.11), (0, y + 0.11)], fill=colour,
                  color=None)
        a.text((-0.1, y), name, pos="left", size="scriptsize")
        a.text((UNIT * n + 0.1, y), str(n), pos="right", size="scriptsize", color="muted")
