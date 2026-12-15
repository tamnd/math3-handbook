"""F4, Chapter 1, fig:ide-project-tree. The folders and files of a new Lake project with Mathlib.

The tree is the one that lake new my_project math made on server3 with Lean 4.36.0 (2026-12-15), with the files that
lake update and lake exe cache get add later (lake-manifest.json and the folder .lake). The files you edit are in the
accent; the files that Lake writes are grey. The program draws each row at the depth of its path, joins each row to
its parent folder, and checks that the parent of each row is a folder listed above it.
"""

from mhb.figlib import FULL, figure, tint

ROWS = [  # path, what it is, do you edit it
    ("my_project/", "the project folder", False),
    ("my_project/lean-toolchain", "the version of Lean", False),
    ("my_project/lakefile.toml", "the name, the libraries, the version of Mathlib", True),
    ("my_project/lake-manifest.json", "the exact commit of each package (Lake writes it)", False),
    ("my_project/MyProject.lean", "the root file: it imports your other files", True),
    ("my_project/MyProject/", "your Lean files", False),
    ("my_project/MyProject/Basic.lean", "a first file", True),
    ("my_project/README.md", "a few words about the project", False),
    ("my_project/.github/", "checks that run on GitHub", False),
    ("my_project/.lake/", "made by Lake: do not edit", False),
    ("my_project/.lake/packages/", "Mathlib and the packages it needs", False),
    ("my_project/.lake/build/", "your compiled files", False),
]


def parent(p):
    return p.rstrip("/").rsplit("/", 1)[0] + "/" if p.rstrip("/").count("/") else None


INDEX = {p: i for i, (p, _, _) in enumerate(ROWS)}
for i, (p, _, _) in enumerate(ROWS):
    q = parent(p)
    assert q is None or (q in INDEX and INDEX[q] < i), p

ALT = ("A file tree. my_project contains lean-toolchain, the version of Lean; lakefile.toml, the name, the libraries "
       "and the version of Mathlib; lake-manifest.json, the exact commit of each package; MyProject.lean, the root "
       "file; the folder MyProject with Basic.lean; README.md; the folder .github with checks that run on GitHub; and "
       "the folder .lake, made by Lake, with packages and build. The files you edit, lakefile.toml, MyProject.lean "
       "and Basic.lean, are marked.")

LH = 0.19
IND = 0.25
CW = 0.066


def tt(s):
    return r"\texttt{" + s.replace("_", r"\_") + "}"


@figure("f4-ide-project-tree", size=(FULL, 2.5), alt=ALT)
def tree(c):
    last_child = {}
    for i, (p, _, _) in enumerate(ROWS):
        if parent(p):
            last_child[parent(p)] = i
    for i, (p, what, edit) in enumerate(ROWS):
        depth = p.rstrip("/").count("/")
        name = p.rstrip("/").rsplit("/", 1)[-1] + ("/" if p.endswith("/") else "")
        y, x = -LH * i, IND * depth
        if depth:
            c.segment((x - IND + 0.07, y), (x - 0.03, y), color="muted", width=0.4)
        if p in last_child:
            c.segment((x + 0.07, y - LH / 2 + 0.02), (x + 0.07, -LH * last_child[p]), color="muted", width=0.4)
        if edit:
            c.rounded_rect(x - 0.02, y - LH / 2 + 0.02, x + CW * len(name) + 0.08, y + LH / 2 - 0.02, 0.03,
                           color="accent", width=0.4, fill=tint("accent", 0.88))
        c.text((x + 0.02, y), tt(name), pos="right", size="scriptsize",
               color="accent" if edit else ("ink" if p.endswith("/") else "muted"))
        if what:
            c.text((2.3, y), what, pos="right", size="scriptsize", color="ink" if edit else "muted")
