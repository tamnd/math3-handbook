"""F4, Chapter 5, fig:mlib-name-parts. Two names of Mathlib cut into their parts, with the meaning of each part.

The statements are the output of #check on server3 (Lean and Mathlib v4.36.0): Nat.succ_le_iff {m n : ℕ} :
m.succ ≤ n ↔ m < n and le_of_lt {a b : α} (hab : a < b) : a ≤ b. The program checks that the parts, joined by
the separators, give the two names, and that each name appears in Section 5.5.
"""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "05-mathlib-layout", "05-mlib-naming.md")
with open(SEC, encoding="utf-8") as f:
    TEXT = f.read()
from mhb.figlib import FULL, figure, tint

SYM = {"ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℝ": r"\mathbb{R}", "ℚ": r"\mathbb{Q}", "→": r"\to",
       "∧": r"\wedge", "∨": r"\vee", "¬": r"\neg", "∀": r"\forall", "∃": r"\exists", "↔": r"\leftrightarrow",
       "∈": r"\in", "×": r"\times", "⟨": r"\langle", "⟩": r"\rangle", "…": r"\dots", "α": r"\alpha", "∘": r"\circ",
       "⊢": r"\vdash", "·": r"\cdot", "≤": r"\le", "≠": r"\ne", "∑": r"\Sigma", "←": r"\leftarrow", "▸": r"\triangleright",
       "₁": r"_1", "₂": r"_2", "₃": r"_3", "ℂ": r"\mathbb{C}", "↑": r"\uparrow", "ₗ": r"_\ell",
       "⇑": r"\Uparrow", "•": r"\bullet", "∣": r"\mid", "⊆": r"\subseteq", "₀": r"_0"}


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
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\~{}")
        elif ch == " ":
            out.append(r"\ ")
        else:
            assert ord(ch) < 128, ch
            out.append(ch)
    return r"\texttt{" + "".join(out) + "}"


def box(c, x, y, w, s, h=0.26, accent=False, size="footnotesize"):
    """A rounded box of width w and height h centred at (x, y) with Lean text s."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, color="accent" if accent else "ink", width=0.6,
                   fill=tint("accent", 0.88) if accent else tint("muted", 0.92))
    c.text((x, y), tt(s), size=size)


ROWS = [
    ("Nat.succ_le_iff", "m.succ ≤ n ↔ m < n",
     [("Nat", ".", "", "the namespace of ℕ"), ("succ", "_", "m.succ", "m + 1"), ("le", "_", "≤", "less or equal"),
      ("iff", "", "↔", "if and only if")]),
    ("le_of_lt", "a < b → a ≤ b",
     [("le", "_", "a ≤ b", "the conclusion"), ("of", "_", "→", "from"), ("lt", "", "a < b", "the hypothesis")]),
]
for name, _, parts in ROWS:
    assert "".join(p + s for p, s, _, _ in parts) == name
    assert f"`{name}`" in TEXT

ALT = ("Two names cut into parts. Nat.succ_le_iff, with the statement m.succ ≤ n ↔ m < n, is cut into Nat (the "
       "namespace, about the natural numbers), succ (m + 1), le (less or equal) and iff (if and only if). le_of_lt, "
       "with the statement a < b → a ≤ b, is cut into le (the conclusion a ≤ b), of (from) and lt (the hypothesis "
       "a < b).")

BW, GAP = 0.62, 0.22


@figure("f4-mlib-name-parts", size=(FULL, 2.4), alt=ALT)
def parts(c):
    for r, (name, stmt, ps) in enumerate(ROWS):
        y = 1.95 - 1.25 * r
        c.text((0.0, y + 0.3), tt(name + " : " + stmt), pos="right", size="small")
        for i, (p, sep, sym, words) in enumerate(ps):
            x = 0.4 + i * (BW + GAP)
            box(c, x, y, BW, p, h=0.26, accent=True, size="small")
            if sep:
                c.text((x + BW / 2 + GAP / 2, y - (0.07 if sep == "_" else 0.04)), tt(sep), size="small")
            c.arrow((x, y - 0.15), (x, y - 0.36), width=0.5, color="muted")
            if sym:
                c.text((x, y - 0.46), tt(sym), size="scriptsize")
                c.text((x, y - 0.62), words, size="scriptsize", color="muted")
            else:
                c.text((x, y - 0.46), words, size="scriptsize", color="muted")
