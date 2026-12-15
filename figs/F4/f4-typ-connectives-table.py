"""F4, Chapter 2, fig:typ-connectives-table. The connectives as types, with their introduction and elimination.

One row for each connective: its Lean form, a term that proves it (introduction) and a way to use a proof of it
(elimination). The terms are those of Section 2.5, each checked by Lean on server3 (Lean 4.36.0, Mathlib fc4f59e5).
The program checks that the table has the eight rows of the text, each with four cells.
"""

from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ"}


def tt(s):
    """Lean source as typewriter text: TeX specials escaped, Unicode symbols set in math."""
    out = []
    for ch in s:
        if ch in SYM:
            out.append("$" + SYM[ch] + "$")
        elif ch in "_#%&{}$":
            out.append("\\" + ch)
        elif ch == "|":
            out.append(r"\textbar{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"

ROWS = [  # connective, Lean form, introduction, elimination
    ("implies", "p → q", "fun hp => …", "hpq hp"),
    ("for all", "∀ x, P x", "fun x => …", "h a"),
    ("and", "p ∧ q", "⟨hp, hq⟩", "h.1   h.2"),
    ("or", "p ∨ q", "Or.inl hp   Or.inr hq", "h.elim f g"),
    ("false", "False", "(no term)", "h.elim"),
    ("not", "¬p", "fun hp => … : False", "hnp hp"),
    ("iff", "p ↔ q", "⟨hpq, hqp⟩", "h.1   h.2"),
    ("exists", "∃ x, P x", "⟨a, ha⟩", "match h with | ⟨x, hx⟩ => …"),
]
assert len(ROWS) == 8 and all(len(r) == 4 for r in ROWS)
HEAD = ["connective", "Lean", "introduction: a proof", "elimination: a use"]
XS = [0.0, 0.8, 1.75, 3.35]

ALT = ("A table of eight rows and four columns: connective, Lean form, introduction and elimination. Implies, p → q: "
       "fun hp => ..., used by hpq hp. For all, ∀ x, P x: fun x => ..., used by h a. And, p ∧ q: the pair of hp and "
       "hq, used by h.1 and h.2. Or, p ∨ q: Or.inl hp or Or.inr hq, used by h.elim f g. False: no term, used by "
       "h.elim. Not, ¬p: fun hp => ... of type False, used by hnp hp. Iff, p ↔ q: a pair of two implications, used "
       "by h.1 and h.2. Exists, ∃ x, P x: the pair of a and ha, used by match.")

RH = 0.21


@figure("f4-typ-connectives-table", size=(FULL, 2.2), alt=ALT)
def table(c):
    top = RH * (len(ROWS) + 1)
    for x, h in zip(XS, HEAD):
        c.text((x + 0.05, top - RH / 2), r"\textbf{" + h + "}", pos="right", size="scriptsize")
    c.segment((0, top - RH), (FULL, top - RH), color="ink", width=0.6)
    for i, row in enumerate(ROWS):
        y = top - RH * (i + 1.5)
        if i % 2 == 1:
            c.rounded_rect(0, y - RH / 2, FULL, y + RH / 2, 0.0, color=tint("muted", 0.93), width=0.1,
                           fill=tint("muted", 0.93))
        c.text((XS[0] + 0.05, y), row[0], pos="right", size="scriptsize")
        for j in (1, 2, 3):
            c.text((XS[j] + 0.05, y), tt(row[j]), pos="right", size="scriptsize",
                   color="accent" if j == 1 else "ink")
    c.segment((0, 0), (FULL, 0), color="ink", width=0.6)
