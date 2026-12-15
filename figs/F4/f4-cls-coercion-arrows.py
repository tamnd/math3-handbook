"""F4, Chapter 4, fig:cls-coercion-arrows. The casts ℕ → ℤ → ℚ → ℝ → ℂ, with two direct casts that skip a type.

The function on each arrow is copied from the pp.coercions false output in Section 4.6, run on server3 (Lean and
Mathlib v4.36.0), and the lemmas Int.cast_natCast and Rat.cast_intCast from the #check output there. The program
checks that these lines are in the text, and checks the two triangles on sample numbers with exact fractions.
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

import math
import os
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "04-structures-and-classes", "06-cls-coercions.md")
with open(SEC, encoding="utf-8") as f:
    text = f.read()
TYPES = ["ℕ", "ℤ", "ℚ", "ℝ", "ℂ"]
CASTS = ["Nat.cast", "Int.cast", "Rat.cast", "Complex.ofReal"]
for line in ["fun n => n.cast : ℕ → ℤ", "fun z => z.cast : ℤ → ℚ", "fun q => q.cast : ℚ → ℝ",
             "fun x => Complex.ofReal x : ℝ → ℂ", "fun n => ↑↑n : ℕ → ℚ"]:
    assert line in text, line
assert "@Int.cast_natCast : ∀ {R : Type u_1} [inst : AddGroupWithOne R] (n : ℕ), ↑↑n = ↑n" in text
assert "@Rat.cast_intCast : ∀ {α : Type u_1} [inst : DivisionRing α] (n : ℤ), ↑↑n = ↑n" in text
for n in range(0, 50):
    assert Fraction(int(n)) == Fraction(n) and complex(float(Fraction(n))) == complex(n)
for z in range(-50, 50):
    assert float(Fraction(z)) == float(z)
CURVES = [(0, 2, "Nat.cast", "Int.cast_natCast", 1), (1, 3, "Int.cast", "Rat.cast_intCast", -1)]

ALT = ("Five types in a row, ℕ, ℤ, ℚ, ℝ and ℂ, with arrows labelled Nat.cast, Int.cast, Rat.cast and "
       "Complex.ofReal. A curved arrow above goes from ℕ to ℚ, labelled Nat.cast and the lemma Int.cast_natCast. "
       "A curved arrow below goes from ℤ to ℝ, labelled Int.cast and the lemma Rat.cast_intCast.")


@figure("f4-cls-coercion-arrows", size=(FULL, 1.9), alt=ALT)
def coercions(c):
    xs, y, r = [0.45, 1.55, 2.65, 3.75, 4.85], 0.95, 0.17
    for x, t in zip(xs, TYPES):
        c.circle((x, y), r, color="ink", width=0.6, fill=tint("muted", 0.92))
        c.text((x, y), "$" + SYM[t] + "$", size="small")
    for i, f in enumerate(CASTS):
        c.arrow((xs[i] + r + 0.03, y), (xs[i + 1] - r - 0.03, y), width=0.6)
        c.text(((xs[i] + xs[i + 1]) / 2, y + 0.11), tt(f), size="tiny")
    for a, b, f, lem, s in CURVES:
        x0, x1 = xs[a], xs[b]
        pts = [(x0 + 0.06 + (x1 - x0 - 0.12) * t / 40, y + s * (r + 0.02 + 0.5 * math.sin(math.pi * t / 40)))
               for t in range(41)]
        c.curve(pts, color="accent", width=0.6, arrow="->")
        c.text(((x0 + x1) / 2, y + s * 0.82), tt(f), size="tiny", color="accent")
        c.text(((x0 + x1) / 2, y + s * 0.97), "equal to the path: " + tt(lem), size="tiny",
               color="muted")
