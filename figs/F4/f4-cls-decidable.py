"""F4, Chapter 4, fig:cls-decidable. From the proposition Nat.Prime 97 to a Boolean and back to a proof.

The instance name, the fields of Decidable, the term made by decide and the error for ∀ x : ℝ, x = x are copied
from outputs in Section 4.7, run on server3 (Lean and Mathlib v4.36.0); the type of of_decide_eq_true was checked
there with #check. The program checks that each name it draws occurs in those outputs, and checks the Boolean
with a trial division of 97.
"""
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

import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "04-structures-and-classes", "07-cls-decidable.md")
with open(SEC, encoding="utf-8") as f:
    text = f.read()
for s in ["Nat.decidablePrime 97", "Decidable.decide : Bool", "Decidable.reflects_decide : (decide p).Reflects p",
          "exact of_decide_eq_true (id (Eq.refl true))", "error: failed to synthesize\n  Decidable (∀ (x : ℝ), x = x)"]:
    assert s in text, s
assert all(97 % d for d in range(2, 97))
VALUE = "true"

ALT = ("Top row: the proposition Nat.Prime 97, an arrow marked instance search to the instance Nat.decidablePrime 97, "
       "an arrow marked decide to the Boolean true. From true, an arrow marked if goes to the then branch, and an "
       "arrow marked of_decide_eq_true goes down to a proof of Nat.Prime 97. Bottom row: the proposition "
       "∀ x : ℝ, x = x, with a dashed arrow marked instance search to a dashed box: no instance.")


@figure("f4-cls-decidable", size=(FULL, 1.9), alt=ALT)
def decidable(c):
    y1, y2 = 1.55, 0.2
    box(c, 0.6, y1, 1.05, "Nat.Prime 97", size="scriptsize")
    box(c, 2.35, y1, 1.55, "Nat.decidablePrime 97", accent=True, size="scriptsize")
    box(c, 3.85, y1, 0.55, VALUE, size="scriptsize")
    c.arrow((1.15, y1), (1.55, y1), width=0.6)
    c.text((1.35, y1 + 0.24), "search", size="tiny", color="muted")
    c.arrow((3.15, y1), (3.55, y1), width=0.6)
    c.text((3.35, y1 + 0.24), tt("decide"), size="tiny", color="muted")
    c.arrow((4.15, y1), (4.55, y1), width=0.6)
    c.text((4.35, y1 + 0.24), tt("if"), size="tiny", color="muted")
    c.text((4.6, y1), "then branch", pos="right", size="tiny")
    c.arrow((3.85, y1 - 0.15), (3.85, 0.95), width=0.6)
    c.text((3.92, 1.15), tt("of_decide_eq_true"), pos="right", size="tiny", color="muted")
    c.text((3.85, 0.82), "a proof of " + tt("Nat.Prime 97"), size="tiny")
    c.segment((0.05, 0.55), (5.25, 0.55), color="muted", width=0.4)
    box(c, 0.75, y2, 1.35, "∀ x : ℝ, x = x", size="scriptsize")
    c.arrow((1.45, y2), (1.85, y2), width=0.6, color="muted", dash="dashed")
    c.text((1.65, y2 + 0.24), "search", size="tiny", color="muted")
    c.rounded_rect(1.9, y2 - 0.13, 3.0, y2 + 0.13, 0.05, color="muted", width=0.5, dash="dashed")
    c.text((2.45, y2), "no instance", size="tiny", color="muted")
