"""F7, Chapter 10, fig:univ-elimination. Which inductive propositions eliminate into every sort.

ROWS lists for each proposition of alg:univ-subsingleton its constructors and the arguments of its constructors
that are data and not indices, read from the declarations in examples/F7/univ and examples/F7/indt. The program
applies the test of def:univ-subsingleton-elim (no constructor, or one constructor with no such argument) and checks
the verdicts against the output of `univ -sub`.
"""

from mhb.figlib import FULL, figure

ROWS = [
    ("False", 0, []),
    ("True", 1, []),
    ("And", 1, []),
    ("Eq", 1, []),
    ("Acc", 1, []),
    ("Or", 2, []),
    ("Exists", 1, [r"w : \alpha"]),
    ("Nonempty", 1, [r"\mathrm{val} : \alpha"]),
    ("Ev", 2, [r"n : \mathbb{N}"]),
]
UNIV_SUB = {"True": "every sort", "False": "every sort", "Eq": "every sort", "And": "every sort",
            "Acc": "every sort", "Or": "Prop only", "Exists": "Prop only", "Nonempty": "Prop only",
            "Ev": "Prop only"}


def verdict(ctors, data):
    return "every sort" if ctors == 0 or (ctors == 1 and not data) else "Prop only"


assert all(verdict(k, d) == UNIV_SUB[n] for n, k, d in ROWS)

H = 2.5
COLS = [0.3, 1.55, 2.75, 4.15]
HEAD = ["proposition", "constructors", "data, not an index", "eliminates into"]
ALT = ("A table with nine rows and four columns: proposition, constructors, data not an index, eliminates into. In "
       "blue: False, 0, none, every sort; True, 1, none, every sort; And, 1, none, every sort; Eq, 1, none, every "
       "sort; Acc, 1, none, every sort. In orange: Or, 2, none, Prop only; Exists, 1, w : alpha, Prop only; "
       "Nonempty, 1, val : alpha, Prop only; Ev, 2, n : N, Prop only.")


@figure("f7-univ-elimination", size=(FULL, H), alt=ALT)
def elimination(c):
    c.view(0, FULL, 0, H)
    y = H - 0.12
    for x, h in zip(COLS, HEAD):
        c.text((x, y), h, pos="right", size="scriptsize", color="muted")
    c.segment((0.2, y - 0.12), (FULL - 0.1, y - 0.12), color="muted", width=0.4)
    for i, (name, k, data) in enumerate(ROWS):
        y = H - 0.38 - 0.235 * i
        v = verdict(k, data)
        col = "series1" if v == "every sort" else "series2"
        c.label((COLS[0], y), rf"\mathrm{{{name}}}", pos="right", size="footnotesize", color=col, gap=0)
        c.label((COLS[1] + 0.35, y), str(k), pos="center", size="footnotesize", gap=0)
        if data:
            c.label((COLS[2], y), data[0], pos="right", size="footnotesize", gap=0)
        else:
            c.text((COLS[2], y), "none", pos="right", size="scriptsize", color="muted", gap=0)
        if v == "every sort":
            c.text((COLS[3], y), "every sort", pos="right", size="scriptsize", color=col, gap=0)
        else:
            c.text((COLS[3], y), r"$\mathrm{Prop}$ only", pos="right", size="scriptsize", color=col, gap=0)
