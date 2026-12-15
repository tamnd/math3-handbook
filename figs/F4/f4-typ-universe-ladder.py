"""F4, Chapter 2, fig:typ-universe-ladder. The universes of Lean as a ladder of bands.

Each rung is a universe, drawn as a band with some of its terms. From the bottom: Prop (the statements 2 + 2 = 4 and
∀ n : ℕ, n + 0 = n), Type (ℕ, ℝ, ℕ → ℝ and Prop), Type 1 (Type and Type → Type) and Type 2 (Type 1). Under Prop
stand proofs of its statements, and under Type stand terms of its types. An arrow goes from a term to its type. The
program checks the rule Sort u : Sort (u + 1) on the names of the rungs.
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

RUNGS = [  # name, level u of Sort u, the terms drawn inside
    ("Prop", 0, ["2 + 2 = 4", "∀ n : ℕ, n + 0 = n"]),
    ("Type", 1, ["ℕ", "ℝ", "ℕ → ℝ", "Prop"]),
    ("Type 1", 2, ["Type", "Type → Type"]),
    ("Type 2", 3, ["Type 1"]),
]
NAMES = {u: name for name, u, _ in RUNGS}
for name, u, terms in RUNGS:  # each rung but the last is a term of the next one
    if u + 1 in NAMES and NAMES[u] != "Prop":
        assert NAMES[u] in RUNGS[u + 1][2]
assert "Prop" in RUNGS[1][2]

ALT = ("Four horizontal bands stacked as a ladder, named on the left from the bottom: Prop = Sort 0, Type = Sort 1, "
       "Type 1 = Sort 2 and Type 2 = Sort 3. The band Prop holds the statements 2 + 2 = 4 and for all n, n + 0 = n; "
       "under it stand the proofs rfl and fun n => rfl, with arrows up to the statements. The band Type holds Prop, "
       "ℕ, ℝ and ℕ → ℝ; under ℕ and ℝ stand the terms 3 and 2.5, with arrows up. The band Type 1 holds Type and "
       "Type → Type, and the band Type 2 holds Type 1. A dashed line joins each band to its name in the band above.")

X0, X1 = 1.05, FULL
BH = 0.32
YS = [0.38, 0.95, 1.52, 2.09]   # the bottom of each band, from Prop up
LINK = 1.75                      # the column of the names of the rungs
ITEMS = {  # band level: [(x, term)]
    0: [(1.12, "2 + 2 = 4"), (2.05, "∀ n : ℕ, n + 0 = n")],
    1: [(LINK, "Prop"), (3.55, "ℕ"), (4.15, "ℝ"), (4.7, "ℕ → ℝ")],
    2: [(LINK, "Type"), (2.9, "Type → Type")],
    3: [(LINK, "Type 1")],
}
LOOSE = [(1.12, 0, "rfl", 0.25), (2.05, 0, "fun n => rfl", 0.35), (3.55, 1, "3", 0.03), (4.15, 1, "2.5", 0.06)]


@figure("f4-typ-universe-ladder", size=(FULL, 2.6), alt=ALT)
def ladder(c):
    for name, u, _ in RUNGS:
        y = YS[u]
        right = 3.45 if u == 0 else X1
        c.rounded_rect(X0, y, right, y + BH, 0.05, color="ink", width=0.6, fill=tint("muted", 0.92))
        c.text((X0 - 0.08, y + BH / 2 + 0.06), r"\textbf{" + tt(name) + "}", pos="left", size="scriptsize")
        c.text((X0 - 0.08, y + BH / 2 - 0.09), tt(f"Sort {u}"), pos="left", size="scriptsize", color="muted")
        for x, t in ITEMS[u]:
            c.text((x, y + BH / 2), tt(t), pos="right", size="scriptsize", color="accent" if x == LINK else "ink")
        if u:  # this band holds the name of the band below
            c.segment((LINK + 0.12, y + BH / 2 - 0.08), (LINK + 0.12, YS[u - 1] + BH), color="accent", width=0.5,
                      dash="dashed")
    for x, u, t, dx in LOOSE:
        y = YS[u] - 0.3
        c.text((x, y), tt(t), pos="right", size="scriptsize", color="accent")
        c.arrow((x + dx, y + 0.08), (x + dx, YS[u] + BH / 2 - 0.08), color="ink", width=0.5)
    c.text((LINK + 0.12, YS[3] + BH + 0.12), r"$\vdots$", size="scriptsize")
    c.text((X1, 0.08), r"arrow: \textit{is a term of}", pos="left", size="scriptsize", color="muted")
