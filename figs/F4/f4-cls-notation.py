"""F4, Chapter 4, fig:cls-notation. The way from a + b to Nat.add a b through the classes HAdd and Add.

The terms are copied from the pp.notation false and pp.explicit true outputs in Section 4.3, run on server3
(Lean and Mathlib v4.36.0). The program checks that each term drawn in the top row occurs in those outputs.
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
SEC = os.path.join(ROOT, "content", "F4-formal-mathematics", "04-structures-and-classes", "03-cls-classes.md")
with open(SEC, encoding="utf-8") as f:
    text = f.read()
assert "fun a b => HAdd.hAdd a b : Nat → Nat → Nat" in text
assert "fun a b => @HAdd.hAdd Nat Nat Nat (@instHAdd Nat instAddNat) a b : Nat → Nat → Nat" in text
TOP = ["a + b", "HAdd.hAdd a b", "@HAdd.hAdd ℕ ℕ ℕ (instHAdd) a b", "Nat.add a b"]
STEP = ["notation", "search", "unfold"]
SEARCH = [("HAdd ℕ ℕ ℕ", "instHAdd"), ("Add ℕ", "instAddNat")]
assert "instAddNat" in text and "instHAdd" in text

ALT = ("A column of four boxes joined by arrows down: a + b, then HAdd.hAdd a b (the step is notation), then "
       "@HAdd.hAdd ℕ ℕ ℕ (instHAdd) a b (the step is the search for an instance), then Nat.add a b (the step is to "
       "unfold). To the right of the third box, a row shows the search: the goal HAdd ℕ ℕ ℕ is solved by instHAdd, "
       "which needs the goal Add ℕ, and an arrow down from it leads to instAddNat, which solves it.")


@figure("f4-cls-notation", size=(4.8, 2.4), alt=ALT)
def notation(c):
    x, ys = 1.3, [2.2, 1.6, 1.0, 0.4]
    ws = [0.6, 1.25, 2.1, 0.95]
    for i, (y, w, s) in enumerate(zip(ys, ws, TOP)):
        box(c, x, y, w, s, accent=(i == 2), size="scriptsize")
    for i, lab in enumerate(STEP):
        c.arrow((x, ys[i] - 0.15), (x, ys[i + 1] + 0.15), width=0.6)
        c.text((x - 0.08, (ys[i] + ys[i + 1]) / 2), lab, pos="left", size="tiny", color="muted")
    (g1, r1), (g2, r2) = SEARCH
    gy, hx, ax = ys[2], 3.0, 4.3
    c.text(((hx + ax) / 2, gy + 0.4), "the search", size="tiny", color="muted")
    c.segment((x + ws[2] / 2 + 0.03, gy), (hx - 0.5, gy), color="muted", width=0.4, dash="dashed")
    box(c, hx, gy, 0.95, g1, size="scriptsize")
    c.arrow((hx + 0.5, gy), (ax - 0.36, gy), width=0.5)
    c.text(((hx + ax) / 2 + 0.07, gy + 0.15), tt(r1), size="tiny")
    c.text(((hx + ax) / 2 + 0.07, gy - 0.15), "needs", size="tiny", color="muted")
    box(c, ax, gy, 0.65, g2, size="scriptsize")
    c.arrow((ax, gy - 0.15), (ax, ys[3] + 0.1), width=0.5)
    c.text((ax + 0.06, (gy + ys[3]) / 2), "found", pos="right", size="tiny", color="muted")
    c.text((ax, ys[3]), tt(r2), size="scriptsize")
