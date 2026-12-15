r"""F4, Chapter 1, fig:ide-unicode. Twenty symbols of Lean and the abbreviations that type them.

In the Lean extension of VS Code and in the web editor, a backslash and a short word give a symbol: \N gives the
symbol for the natural numbers. The table lists twenty symbols that this book uses most, in four groups. The
abbreviations were read from the file abbreviations.json of the vscode-lean4 repository on 2026-12-15. The program
checks that no abbreviation appears twice and that each symbol is one character.
"""

from mhb.figlib import FULL, figure, tint

GROUPS = [
    ("numbers", [("ℕ", "N"), ("ℤ", "Z"), ("ℚ", "Q"), ("ℝ", "R"), ("∣", "|")]),
    ("logic", [("∀", "forall"), ("∃", "exists"), ("∧", "and"), ("∨", "or"), ("¬", "not")]),
    ("arrows and order", [("→", "to"), ("↔", "iff"), ("←", "l"), ("≤", "le"), ("≠", "ne")]),
    ("sets and brackets", [("∈", "in"), ("⊆", "sub"), ("∩", "cap"), ("⟨", "<"), ("⟩", ">")]),
]
ALL = [ab for _, g in GROUPS for _, ab in g]
assert len(ALL) == 20 and len(set(ALL)) == 20
assert all(len(s) == 1 for _, g in GROUPS for s, _ in g)
TEX = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℚ": r"\mathbb{Q}", "ℝ": r"\mathbb{R}", "∣": r"\mid",
       "∀": r"\forall", "∃": r"\exists", "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "→": r"\to",
       "↔": r"\leftrightarrow", "←": r"\leftarrow", "≤": r"\le", "≠": r"\ne", "∈": r"\in", "⊆": r"\subseteq",
       "∩": r"\cap", "⟨": r"\langle", "⟩": r"\rangle"}

ALT = ("A table in four columns: numbers, logic, arrows and order, sets and brackets. Each column has five rows with a "
       "symbol and its abbreviation. Numbers: N with backslash N, Z with backslash Z, Q with backslash Q, R with "
       "backslash R, divides with backslash bar. Logic: for all with backslash forall, exists with backslash "
       "exists, and with backslash and, or with backslash or, not with backslash not. Arrows and order: arrow with "
       "backslash to, if and only if with backslash iff, left arrow with backslash l, at most with backslash le, not "
       "equal with backslash ne. Sets and brackets: element with backslash in, subset with backslash sub, "
       "intersection with backslash cap, and the angle brackets with backslash less than and backslash greater than.")

COLW = FULL / 4
LH = 0.24


def esc(s):
    return s.replace("<", r"\textless{}").replace(">", r"\textgreater{}").replace("|", r"\textbar{}")


@figure("f4-ide-unicode", size=(FULL, 1.75), alt=ALT)
def table(c):
    for k, (title, rows) in enumerate(GROUPS):
        x = k * COLW
        c.rounded_rect(x + 0.03, -LH * 5 - 0.05, x + COLW - 0.03, 0.3, 0.05, color="muted", width=0.4,
                       fill=tint("muted", 0.95) if k % 2 else "white")
        c.text((x + COLW / 2, 0.15), r"\textit{" + title + "}", pos="center", size="scriptsize", color="muted")
        for j, (sym, ab) in enumerate(rows):
            y = -LH * j - 0.08
            c.label((x + 0.35, y), TEX[sym], pos="center", size="small", color="accent")
            c.text((x + 0.6, y), r"\texttt{\textbackslash " + esc(ab) + "}", pos="right", size="scriptsize")
